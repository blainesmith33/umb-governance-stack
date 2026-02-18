AI Diagnostician — Execution & Remote Ops (How to Use)

This project can run diagnostics/fixes locally or over SSH to remote machines. Remote execution is fail-closed and requires host key pinning.

Quick start
Local (no SSH)

Dry run:

python agent.py --dry-run


Live run:

python agent.py


If your agent.py uses different flags, use whatever your project already uses — the key idea is: no TARGET env var = local.

Remote (SSH) usage

Remote runs require two things:

TARGET – the host to connect to

TARGET_HOSTKEY_SHA256 – the exact expected SSH host key fingerprint

Step A — Pin the host key (one-time per remote machine)

You want the host key to be in your known_hosts file before you run fixes.

Option 1: The host is already in known_hosts
ssh-keygen -F <host> -f ~/.ssh/known_hosts


Then print fingerprints for that host’s entries:

ssh-keygen -F <host> -f ~/.ssh/known_hosts | ssh-keygen -lf -


Look for a line containing SHA256:... and copy that fingerprint.

Option 2: The host is NOT in known_hosts yet

Add it:

ssh-keyscan -H <host> >> ~/.ssh/known_hosts


Then print its fingerprint:

ssh-keygen -F <host> -f ~/.ssh/known_hosts | ssh-keygen -lf -


✅ Save the SHA256:... value somewhere (password manager note, README, etc.)

Important: ssh-keyscan is convenient but does not prove the host is genuine. If this is a high-trust environment, verify the host key out-of-band (console, IPMI/iDRAC, datacenter sheet, etc.).

Step B — Run remotely (every time)

Set these environment variables:

export TARGET="user@host"
export TARGET_HOSTKEY_SHA256="SHA256:PASTE_THE_REAL_FINGERPRINT"


Then run as usual:

Dry run:

python agent.py --dry-run


Live run:

python agent.py


If the host key doesn’t match, the run aborts before any command executes.

Troubleshooting
“Remote target requires pinning: set TARGET_HOSTKEY_SHA256…”

You forgot to set:

export TARGET_HOSTKEY_SHA256="SHA256:..."

“No pinned host key for '<host>' in known_hosts…”

Your ~/.ssh/known_hosts doesn’t contain the host.

Run:

ssh-keyscan -H <host> >> ~/.ssh/known_hosts
ssh-keygen -F <host> -f ~/.ssh/known_hosts | ssh-keygen -lf -

“Host key fingerprint mismatch…”

This is a big deal.

It usually means one of these is true:

you’re connecting to the wrong machine/DNS/IP

the remote machine’s host key changed (reinstall)

MITM attack / hostile network

you pinned the wrong fingerprint

Do not bypass this casually.

Optional: Use a dedicated known_hosts file per project

You can set:

export KNOWN_HOSTS_PATH="$PWD/.known_hosts"


Then pin host keys into that file instead of your global SSH config:

ssh-keyscan -H <host> >> ./.known_hosts
ssh-keygen -F <host> -f ./.known_hosts | ssh-keygen -lf -

Safety defaults (what is blocked)

Even if approved, execution is blocked if the command tries to:

access sensitive paths like /home, /root, .ssh, /etc/shadow

use bulk copy/exfil tools like tar, rsync, scp, base64, nc, curl, wget

run shell programs directly (bash, sh, etc.)

Recommended helper: one-liner to print the fingerprint you need
host="<host>"
ssh-keygen -F "$host" -f "${KNOWN_HOSTS_PATH:-$HOME/.ssh/known_hosts}" | ssh-keygen -lf -
