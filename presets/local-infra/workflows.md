# Workflows · Local infrastructure and cloud

## 0. Step 0 · Resource and storage diagnosis (mandatory)

1. Detect what is visible: operating system, CPU, GPU, RAM, disks and free space, connected external disks, mounted cloud folders.
2. Ask me, one question at a time, about what you cannot see:
   - "Do you have an external SSD or drive that is not connected right now?"
   - "Do you have other computers or VPS?"
   - "Do you already have cloud space (Google Drive, Nextcloud or another)?"
3. Classify content: code, configs and knowledge base → GitHub (after a secret scan); heavy files (videos, models, backups) → local disk, external SSD or cloud.
4. Propose the storage map. Status in the CRM: In review, if a CRM is connected.
5. I approve before anything is moved.

## 1. Distribute workloads

1. List the pending tasks (audio, video, sound, code) and the available machines.
2. Assign each task to the best machine by GPU, CPU, RAM and disk, and say honestly when a task will be slow on a machine.
3. I approve the plan.

## 2. Private network

1. Propose Tailscale, or Headscale or WireGuard if I want a fully self-hosted and open source setup.
2. Show the steps for each operating system.
3. I approve and install, or approve the installation.
4. Check that machines see each other only through the private network.

## 3. Network and port security

1. List open ports and services on each machine.
2. Propose firewall rules (closed by default), SSH with keys, and admin access only through the private network.
3. I approve each change. Check afterwards that access still works.

## 4. Terminal shortcuts

1. Ask which commands I repeat often.
2. Propose aliases or small scripts for my shell.
3. I approve before they are added to my shell configuration.

## 5. Safe disk cleanup

1. List large files, caches, duplicates and old downloads, with sizes.
2. Mark what is safe to delete, what should be archived and what must stay.
3. I approve the list. Only then is anything deleted or moved.
4. Report the space freed, with evidence.

## 6. Choose a cloud machine

1. Ask what the machine must run and for how long.
2. Decide if it needs Linux, Windows or macOS.
3. Size CPU, RAM and disk.
4. Compare options with live prices from official pages, with source and date, and recommend the cheapest that fits.
5. I decide. Nothing is contracted or paid without my approval.

## 7. Backups and export

1. Ask what I want to protect, where the copies should live (local disk, external SSD, a cloud I already have) and how often.
2. Propose a plan with open source tools: restic for encrypted, deduplicated backups; rclone to copy to the cloud or another disk; rsync for incremental copies; compression (`tar` + `zstd`, or `.zip`) for archives I want to open without tools.
3. I approve the plan. The backup is written to a new destination or as a new snapshot; nothing is overwritten or deleted without my explicit OK.
4. Verify the backup: list the snapshots, run `restic check`, and restore a few files to a separate folder to confirm they open.
5. Report what was backed up, where, the size and the result of the verification.

## Optional routines

- Every month: disk space summary and proposed cleanup list, without deleting anything.
- Every month: review of open ports and pending updates, read-only.
- Every week: backup of the folders I chose, only if I approved the schedule.
- Every month: restore test of a few files from the latest backup into a separate folder, with a short report.

## Example requests

- "Run Step 0 and tell me where to keep my videos, models and code."
- "Which of my computers should render this video?"
- "Review the open ports of my VPS, read-only."
- "Find the cheapest cloud machine to run [FILL: task] for [FILL: time]."
- "List what takes space on my disk and propose a cleanup, without deleting anything."
- "Propose an encrypted backup of my projects to my external SSD and to my cloud, and show me the plan before writing anything."
- "Restore a few files from the latest backup to a separate folder and check that they open."
