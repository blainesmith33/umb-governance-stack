import os
import json
import re
import shlex
import subprocess
import hashlib
import socket
from datetime import datetime, timezone
from pathlib import Path
from typing import Iterable, Any

# --- Capability import shim (prevents ImportError at import-time) ---
# Your error shows Capability is NOT exported from capabilities.registry.
# This shim tries common locations, and if not found, it uses raw strings.
try:
    from capabilities.registry import Capability  # type: ignore
except Exception:
    try:
        from capabilities.types import Capability  # type: ignore
    except Exception:
        try:
            from capabilities.capability import Capability  # type: ignore
        except Exception:
            Capability = None  # type: ignore

from capabilities.resolver import resolve_capabilities
from execution.safety import safety_check
from execution.approval import (
    prompt_approval,
    prompt_step_approval,
    ApprovalDecision,
    build_approval_record,
    command_hash,
)
from execution.logger import RunLogger
from execution.transcript import ExecutionTranscript
from execution.run_artifact import RunArtifact, RunArtifactError


def _utc_now_z() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def _step_hash(capability_id: str, step_id: str, argv: list[str], needs_sudo: bool, target: str | None) -> str:
    # Deterministic step hash: binds capability + step id + argv + sudo flag + target label (not hostkey)
    payload = {
        "capability_id": capability_id,
        "step_id": step_id,
        "argv": argv,
        "needs_sudo": bool(needs_sudo),
        "target": target or "local",
    }
    b = json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
    return hashlib.sha256(b).hexdigest()


def _make_step_id(idx: int, label: str | None) -> str:
    if label:
        s = re.sub(r"[^a-z0-9_]+", "_", label.strip().lower())
        s = re.sub(r"_+", "_", s).strip("_")
        if s:
            return s[:48]
    return f"step_{idx}"


def _target_binding(target: str | None) -> dict:
    # Match approvals schema target_binding (type, label, and SSH details if present)
    if target:
        return {
            "type": "SSH",
            "label": os.environ.get("TARGET_LABEL", "").strip() or target,
            "host": target,
            "user": os.environ.get("TARGET_USER", "").strip() or os.environ.get("USER", "").strip() or "unknown",
            "port": int(os.environ.get("TARGET_PORT", "22")),
            "hostkey_sha256": os.environ.get("TARGET_HOSTKEY_SHA256", "").strip() or "SHA256:UNKNOWN",
        }
    return {
        "type": "LOCAL",
        "label": os.environ.get("TARGET_LABEL", "").strip() or socket.gethostname(),
    }


def _load_metadata_hashes(run_dir: Path) -> tuple[str, str, str]:
    # returns (run_id, policy_hash, registry_hash)
    md_path = run_dir / "metadata.json"
    if not md_path.exists():
        # fall back to env-based identity; hashes unknown
        run_id = os.environ.get("AIAGENT_RUN_ID", run_dir.name)
        return run_id, "0" * 64, "0" * 64
    md = json.loads(md_path.read_text(encoding="utf-8"))
    run_id = md.get("run_id") or os.environ.get("AIAGENT_RUN_ID", run_dir.name)
    policy_hash = (md.get("policy") or {}).get("sha256") or ("0" * 64)
    registry_hash = (md.get("registry") or {}).get("sha256") or ("0" * 64)
    return run_id, policy_hash, registry_hash

RunArtifactError


def _coerce_capability(capability_id: str):
    """
    Try to convert string capability_id into whatever Capability type your project uses.
    If Capability can't be imported or constructed, fall back to the raw string.
    """
    if Capability is None:
        return capability_id
    try:
        # If Capability is an Enum
        return Capability(capability_id)
    except Exception:
        # If it's already a valid id string for resolver
        return capability_id


def _policy_allows(argv: list[str], use_sudo: bool, target: str | None) -> tuple[bool, str]:
    banned_tools = {"tar", "rsync", "scp", "sftp", "dd", "nc", "netcat", "base64", "curl", "wget"}
    banned_paths = {"/home", "/root", "/etc/shadow"}
    banned_substrings = {".ssh/", "id_rsa", "id_ed25519", "authorized_keys", "known_hosts"}

    if not argv:
        return False, "Empty argv"

    prog = argv[0].split("/")[-1]

    if prog in {"bash", "sh", "zsh", "fish", "dash", "ksh"}:
        return False, f"Blocked shell execution: {prog}"

    if prog in banned_tools:
        return False, f"Blocked dangerous tool: {prog}"

    for a in argv[1:]:
        for p in banned_paths:
            if a == p or a.startswith(p + "/"):
                return False, f"Blocked sensitive path access: {a}"
        for s in banned_substrings:
            if s in a:
                return False, f"Blocked sensitive reference: {a}"

    if target and prog in {"scp", "rsync", "tar"}:
        return False, "Blocked remote data exfiltration attempt"

    return True, "Allowed"


def _normalize_command_item(item: Any) -> tuple[str | None, list[str], bool]:
    def _clean_label(x: Any) -> str | None:
        if isinstance(x, str) and x.strip():
            return x.strip()
        return None

    if not isinstance(item, dict):
        raise ValueError(f"Invalid command item type (must be dict with argv): {type(item).__name__}")

    label = _clean_label(item.get("label"))
    argv = item.get("argv")
    needs_sudo = bool(item.get("needs_sudo", False))

    if not isinstance(argv, list) or not all(isinstance(s, str) and s.strip() for s in argv):
        raise ValueError(f"Invalid argv (must be list[str]): {item!r}")

    return label, [s.strip() for s in argv], needs_sudo


    if isinstance(item, str):
        argv = shlex.split(item)
        if not argv:
            raise ValueError(f"Empty command string: {item!r}")
        return None, argv

    if isinstance(item, dict):
        label = _clean_label(item.get("label"))

        argv = item.get("argv")
        if argv is not None:
            if not isinstance(argv, list) or not all(isinstance(s, str) and s.strip() for s in argv):
                raise ValueError(f"Invalid argv (must be list[str]): {item!r}")
            return label, [s.strip() for s in argv]

        cmd = item.get("cmd")
        if isinstance(cmd, str) and cmd.strip():
            argv = shlex.split(cmd)
            if not argv:
                raise ValueError(f"Empty cmd after split: {item!r}")
            return label, argv

        raise ValueError(f"Invalid command item (missing cmd/argv): {item!r}")

    raise ValueError(f"Invalid command item type: {type(item).__name__}: {item!r}")


def _get_target() -> str | None:
    t = os.environ.get("TARGET", "").strip()
    return t or None


def _get_known_hosts_path() -> str:
    p = os.environ.get("KNOWN_HOSTS_PATH", "").strip()
    if p:
        return p
    return str(Path.home() / ".ssh" / "known_hosts")


def _target_host_part(target: str) -> str:
    if "@" in target:
        return target.split("@", 1)[1]
    return target


def _verify_remote_host_pinned(target: str, transcript: ExecutionTranscript) -> None:
    """
    Verifies that the SSH fingerprint for the target matches the expected fingerprint.
    """
    expected = os.environ.get("TARGET_HOSTKEY_SHA256", "").strip()
    if not expected:
        raise RuntimeError(
            "Remote target requires pinning: set TARGET_HOSTKEY_SHA256 to the expected SSH host key fingerprint "
            "(format like 'SHA256:...')."
        )

    known_hosts = _get_known_hosts_path()
    host = _target_host_part(target)

    if not Path(known_hosts).exists():
        raise RuntimeError(f"known_hosts not found at {known_hosts}. Create it and pin the host key, then rerun.")

    found = subprocess.run(
        ["ssh-keygen", "-F", host, "-f", known_hosts],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    if found.returncode != 0 or not found.stdout.strip():
        raise RuntimeError(
            f"No pinned host key for '{host}' in {known_hosts}. Add it (after verifying out-of-band), then rerun."
        )

    fp = subprocess.run(
        ["ssh-keygen", "-lf", "-"],
        input=found.stdout,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    if fp.returncode != 0:
        raise RuntimeError(f"Failed to compute host key fingerprint from known_hosts: {fp.stderr.strip()}")

    if expected not in fp.stdout:
        raise RuntimeError(
            f"Host key fingerprint mismatch for '{host}'. Expected {expected} but known_hosts has:\n{fp.stdout.strip()}"
        )

    transcript.render_event({"event": "remote_identity_verified", "target": target, "known_hosts": known_hosts, "fingerprint": expected})


def _ssh_argv(target: str, argv: list[str]) -> list[str]:
    known_hosts = _get_known_hosts_path()
    remote_cmd = " ".join(shlex.quote(a) for a in argv)

    return [
        "ssh",
        "-T",
        "-o", "BatchMode=yes",
        "-o", "StrictHostKeyChecking=yes",
        "-o", f"UserKnownHostsFile={known_hosts}",
        "-o", "IdentitiesOnly=yes",
        "-o", "ForwardAgent=no",
        "-o", "ClearAllForwardings=yes",
        "-o", "PermitLocalCommand=no",
        "-o", "ExitOnForwardFailure=yes",
        "-o", "RequestTTY=no",
        "-o", "KbdInteractiveAuthentication=no",
        "-o", "PasswordAuthentication=no",
        "-o", "ConnectTimeout=10",
        "-o", "ServerAliveInterval=15",
        "-o", "ServerAliveCountMax=2",
        target,
        remote_cmd,
    ]


def _step_approval_enabled() -> bool:
    return os.environ.get("STEP_APPROVAL", "0").strip() == "1"


def run_fixes(
    capabilities: Iterable[Any],
    *,
    dry_run: bool = True,
    allow_sudo: bool = False,
) -> None:
    logger = RunLogger()
    transcript = ExecutionTranscript()
    # Run artifact bundle (schemas-first)
    run_dir = Path(os.environ.get("AIAGENT_RUN_DIR", "data/runs")) / os.environ.get("AIAGENT_RUN_ID", "run")
    run_dir = Path(os.environ.get("AIAGENT_RUN_DIR", str(run_dir)))
    artifact = RunArtifact(run_dir)

    run_id, policy_hash, registry_hash = _load_metadata_hashes(run_dir)

    approvals_out: list[dict] = []
    plan_steps: list[dict] = []
    plan_created_utc = _utc_now_z()


    resolved = resolve_capabilities(list(capabilities))

    mode = "DRY-RUN (no changes will be made)" if dry_run else "LIVE RUN (system may change)"
    target = _get_target()
    target_str = f" (remote: {target})" if target else " (local)"
    step_approval = _step_approval_enabled()

    print(f"\n=== MODE: {mode}{target_str} ===\n")
    transcript.write(f"mode: {mode}{target_str}")
    transcript.write(f"step_approval: {'enabled' if step_approval else 'disabled'}")

    if target:
        _verify_remote_host_pinned(target, transcript)

    for capability, commands in resolved.items():
        cap_name = getattr(capability, "value", None) or str(capability)

        logger.emit("capability", {"name": cap_name})
        transcript.render_event({"event": "capability", "name": cap_name})

        normalized: list[tuple[str | None, list[str], bool]] = []
        raw_commands: list[list[str]] = []
        for item in commands:
            label, argv, needs_sudo = _normalize_command_item(item)
            normalized.append((label, argv, needs_sudo))
            raw_commands.append(argv)

        safety_check(raw_commands, allow_sudo=allow_sudo)

        cap_decision = prompt_approval(f"Execute commands for capability '{cap_name}'?")

        logger.emit("approval", {"capability": cap_name, "decision": cap_decision.name})
        transcript.render_event({"event": "approval", "decision": cap_decision.name})

        if cap_decision == ApprovalDecision.SKIP:
            transcript.write("status: skipped")
            continue

        cap_wants_sudo = cap_decision == ApprovalDecision.RUN_WITH_SUDO

        if cap_wants_sudo and not allow_sudo:
            transcript.write("status: blocked (sudo not allowed)")
            logger.emit("error", {"capability": cap_name, "message": "sudo requested but policy disallows allow_sudo"})
            continue

        planned_argvs = []
        for item in normalized:
            # normalized may be (step, argv) OR (step, label, argv) OR more fields.
            # In all supported tuple/list forms, argv is the *last* element.
            if isinstance(item, dict):
                argv = item.get('argv')
            else:
                argv = item[-1]
            if not isinstance(argv, list):
                raise TypeError(f"normalized item does not contain argv list: {item!r}")
            planned_argvs.append((['sudo'] + argv) if cap_wants_sudo else argv)
        cap_record = build_approval_record(
            scope="capability",
            capability=cap_name,
            decision=cap_decision,
            target=target,
            sudo=cap_wants_sudo,
            planned_argvs=planned_argvs,
        )
        transcript.render_event({"event": "approval_record", "record": cap_record.to_dict()})
        logger.emit("approval_record", cap_record.to_dict())        # Persist capability-level approval (schema v1.0)
        _capd = cap_record.to_dict() if hasattr(cap_record, "to_dict") else dict(cap_record)
        approvals_out.append({
            "approval_id": _capd.get("approval_id") or f"{run_id}-cap-{cap_name}",
            "scope": "capability",
            "state": "GRANTED" if cap_decision.name.startswith("RUN") else ("SKIP" if cap_decision == ApprovalDecision.SKIP else "DENIED"),
            "created_utc": _capd.get("ts_utc") or _utc_now_z(),
            "approver": _capd.get("approver") or os.environ.get("USER", "unknown"),
            "method": "human_confirm",
            "capability_id": cap_name,
            "step_id": "capability",
            "step_hash": hashlib.sha256(json.dumps(planned_argvs, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")).hexdigest(),
            "target_binding": _target_binding(target),
            "policy_hash": policy_hash,
            "registry_hash": registry_hash,
        })



        if not step_approval:
            for label, argv, needs_sudo in normalized:
                if label:
                    print(f"\n>>> {label}")
                    transcript.write(f"step: {label}")

                use_sudo = cap_wants_sudo or needs_sudo
                final_argv = (["sudo"] + argv) if use_sudo else argv
                printable = (f"[{target}] " if target else "") + " ".join(final_argv)

                allowed, reason = _policy_allows(final_argv, cap_wants_sudo, target)
                if not allowed:
                    print(f">>> {printable}")
                    logger.emit("error", {"command": printable, "message": f"POLICY BLOCK: {reason}"})
                    transcript.render_event({"event": "blocked", "command": printable, "reason": reason})
                    raise RuntimeError(f"Execution blocked by policy: {reason}")

                h = command_hash(target=target, argv=final_argv, sudo=cap_wants_sudo)
                exec_argv = _ssh_argv(target, final_argv) if target else final_argv

                print(f">>> {printable}")

                if dry_run:
                    result = "dry-run"
                else:
                    subprocess.run(exec_argv, check=True)
                    result = "success"

                logger.emit("command", {"command": printable, "hash": h, "sudo": cap_wants_sudo, "dry_run": dry_run, "result": result, "target": target or "local"})
                transcript.render_event({"event": "command", "command": printable, "hash": h, "sudo": cap_wants_sudo, "dry_run": dry_run, "result": result, "target": target or "local"})

            continue

        for idx, (label, argv, needs_sudo) in enumerate(normalized, start=1):
            if label:
                print(f"\n>>> {label}")
                transcript.write(f"step: {label}")

            default_use_sudo = cap_wants_sudo or needs_sudo
            default_final = (["sudo"] + argv) if default_use_sudo else argv
            default_printable = (f"[{target}] " if target else "") + " ".join(default_final)

            step_decision = prompt_step_approval(
                capability=cap_name,
                step_index=idx,
                step_label=label,
                printable_cmd=default_printable,
                target=target,
            )

            transcript.render_event({"event": "step_decision", "decision": step_decision.name, "step_index": idx, "step_label": label, "command": default_printable})
            logger.emit("step_decision", {"capability": cap_name, "decision": step_decision.name, "step_index": idx, "step_label": label, "command": default_printable, "target": target or "local"})

            if step_decision == ApprovalDecision.SKIP:
                continue

            step_use_sudo = step_decision == ApprovalDecision.RUN_WITH_SUDO

            if step_use_sudo and not allow_sudo:
                transcript.render_event({"event": "blocked", "command": default_printable, "reason": "sudo not allowed by policy (allow_sudo=False)"})
                logger.emit("error", {"command": default_printable, "message": "sudo requested but policy disallows allow_sudo"})
                continue

            use_sudo = step_use_sudo or needs_sudo
            final_argv = (["sudo"] + argv) if use_sudo else argv
            printable = (f"[{target}] " if target else "") + " ".join(final_argv)

            step_record = build_approval_record(
                scope="step",
                capability=cap_name,
                decision=step_decision,
                target=target,
                sudo=step_use_sudo,
                planned_argvs=[final_argv],
                step_index=idx,
                step_label=label,
            )
            transcript.render_event({"event": "approval_record", "record": step_record.to_dict()})
            logger.emit("approval_record", step_record.to_dict())            # Persist step-level approval (schema v1.0)
            _stepd = step_record.to_dict() if hasattr(step_record, "to_dict") else dict(step_record)
            step_id = _make_step_id(idx, label)
            step_hash = _step_hash(cap_name, step_id, argv, bool(needs_sudo or cap_wants_sudo), target)
            approvals_out.append({
                "approval_id": _stepd.get("approval_id") or f"{run_id}-{cap_name}-{step_id}",
                "scope": "step",
                "state": "GRANTED" if step_decision.name.startswith("RUN") else ("SKIP" if step_decision == ApprovalDecision.SKIP else "DENIED"),
                "created_utc": _stepd.get("ts_utc") or _utc_now_z(),
                "approver": _stepd.get("approver") or os.environ.get("USER", "unknown"),
                "method": "human_confirm",
                "capability_id": cap_name,
                "step_id": step_id,
                "step_hash": step_hash,
                "target_binding": _target_binding(target),
                "policy_hash": policy_hash,
                "registry_hash": registry_hash,
            })

            # If approved-to-run, add to authorized plan (written at end of run)
            if step_decision.name.startswith("RUN"):
                plan_steps.append({
                    "step_hash": step_hash,
                    "capability_id": cap_name,
                    "step_id": step_id,
                    "risk_tier": "yellow",
                    "argv": (["sudo"] + argv) if (cap_wants_sudo or needs_sudo) else argv,
                    "needs_sudo": bool(cap_wants_sudo or needs_sudo),
                    "remote_ok": True,
                    "timeout_seconds": 60,
                    "expected_exit_codes": [0],
                    "artifacts": [],
                    "evidence_outputs": [],
                })



            allowed, reason = _policy_allows(final_argv, step_use_sudo, target)
            if not allowed:
                print(f">>> {printable}")
                logger.emit("error", {"command": printable, "message": f"POLICY BLOCK: {reason}"})
                transcript.render_event({"event": "blocked", "command": printable, "reason": reason})
                raise RuntimeError(f"Execution blocked by policy: {reason}")

            h = command_hash(target=target, argv=final_argv, sudo=step_use_sudo)
            exec_argv = _ssh_argv(target, final_argv) if target else final_argv

            print(f">>> {printable}")

            if dry_run:
                result = "dry-run"
            else:
                subprocess.run(exec_argv, check=True)
                result = "success"

            logger.emit("command", {"command": printable, "hash": h, "sudo": step_use_sudo, "dry_run": dry_run, "result": result, "target": target or "local"})
            transcript.render_event({"event": "command", "command": printable, "hash": h, "sudo": step_use_sudo, "dry_run": dry_run, "result": result, "target": target or "local"})


    # --- Persist run bundle artifacts (schemas-first, fail-closed) ---
    try:
        # approvals.json
        artifact.write_json("approvals.json", {
            "schema_version": "1.0",
            "run_id": run_id,
            "created_utc": _utc_now_z(),
            "approvals": approvals_out,
        })

        # plan.json (authorized execution plan)
        if target:
            target_obj = {
                "type": "SSH",
                "label": os.environ.get("TARGET_LABEL", "").strip() or target,
                "host": target,
                "user": os.environ.get("TARGET_USER", "").strip() or (os.environ.get("USER", "").strip() or "unknown"),
                "port": int(os.environ.get("TARGET_PORT", "22")),
                "hostkey_sha256": os.environ.get("TARGET_HOSTKEY_SHA256", "").strip() or "SHA256:UNKNOWN",
            }
        else:
            target_obj = {
                "type": "LOCAL",
                "label": os.environ.get("TARGET_LABEL", "").strip() or socket.gethostname(),
            }

        artifact.write_json("plan.json", {
            "schema_version": "1.0",
            "plan_id": run_id,
            "created_utc": plan_created_utc,
            "target": target_obj,
            "steps": plan_steps,
        })

        # finalize hashes (requires metadata.json + plan.json + approvals.json + events.jsonl)
        artifact.finalize_hashes()

    except RunArtifactError as e:
        # Fail closed: schema / hashing violations are fatal
        raise RuntimeError(f"Run artifact bundle failure: {e}") from e

def run_fix(capability_id: str, *, dry_run: bool = True, allow_sudo: bool = False) -> None:
    cap = _coerce_capability(capability_id)
    run_fixes([cap], dry_run=dry_run, allow_sudo=allow_sudo)
