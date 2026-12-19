# Preset · Local infrastructure and cloud

For beginners and advanced users who want their computers, servers and storage organized, connected and secure: where to keep each type of file, how to split heavy work (audio, video, code) between machines, private networks with Tailscale or open source alternatives, network and port security, terminal shortcuts, safe disk cleanup, backups and export, and choosing the cheapest cloud machine that fits the task.

## What it does

- **Step 0 · Resource and storage diagnosis (mandatory):** detects what is visible on your computer and **asks you about resources it cannot see** (a disconnected external SSD, other computers or VPS, cloud space you already have) before recommending where to keep each thing.
- **Storage strategy:** code, configs and knowledge base go to **GitHub** for free, always after a secret scan. Heavy files (videos, models, backups) go to local disk, external SSD or cloud (Google Drive, Nextcloud or another), depending on what you have.
- **Workload distribution:** decides which machine runs audio, video, sound or code tasks, according to GPU, CPU, RAM and disk.
- **Private network:** Tailscale, and 100% open source alternatives such as Headscale (self-hosted control server) and WireGuard.
- **Network and port security:** firewall (UFW or nftables), SSH with keys, no admin ports exposed to the internet.
- **Terminal shortcuts** and **safe disk cleanup** (always with your approval before deleting).
- **Backups and export:** local and cloud backups that are 100% open source and cost USD 0 in extra APIs: encrypted, deduplicated backups with restic, copies to the cloud or another disk with rclone, and incremental copies with rsync. Compression when it helps, and a periodic restore test to prove that the backup really works. Always with your OK before overwriting or deleting anything.
- **Cloud research:** compares Linux VPS, Windows machines and Mac machines in the cloud according to the task, and looks for the cheapest option available, with prices checked live and sources.

## Team of bots

| Bot | What it does | Never without your approval |
|---|---|---|
| Main bot (infra orchestrator) | Runs Step 0, plans and splits workloads between machines | Creates bots, connects apps or buys servers |
| Storage | Inventories disks and cloud space and proposes where each type of file goes | Moves, syncs or deletes files |
| Network and security | Private network, firewall, SSH keys, port review | Opens ports, changes firewall or SSH settings |
| Cloud research | Sizes and compares cloud machines with live prices and sources | Contracts, pays or creates accounts |

## Open source tools, in priority order

| Task | 1st | 2nd | 3rd | macOS / Windows / Linux notes |
|---|---|---|---|---|
| Disk and hardware inventory | Built-in commands (`df`, `diskutil`, `system_profiler`, `lsblk`, PowerShell `Get-PSDrive` / `Get-CimInstance`) | — | — | Commands differ by system; the bot uses the ones of your system |
| Disk usage view | ncdu | Built-in storage settings | — | Commands differ by system. On Windows, if ncdu is not available, use the built-in storage settings. Install ncdu with Homebrew (macOS) or Winget/Scoop (Windows) |
| Secret scan before pushing to GitHub | gitleaks | git-secrets | Manual review of the diff | Same on the three systems |
| Private network | Tailscale (free personal plan; client open source) | Headscale (self-hosted, open source) + Tailscale clients | WireGuard (manual configuration) | Tailscale and WireGuard have apps for macOS, Windows, Linux, Android and iOS |
| Firewall | UFW (Linux) | nftables (Linux) | Built-in firewall of macOS or Windows Defender Firewall | UFW and nftables are for Linux servers; desktops use their system firewall |
| Remote access | SSH with keys (OpenSSH) | SSH over the private network only | — | OpenSSH is included on macOS, Windows 10+ and Linux |
| Terminal shortcuts | Shell aliases and functions in your shell config | Small scripts | — | zsh on macOS, PowerShell on Windows, bash or zsh on Linux |
| Sync heavy files to cloud or external disk | rclone | Nextcloud client | Syncthing (between your own devices) | Same on the three systems |
| Encrypted backups | restic | BorgBackup | rsync (unencrypted incremental copies) | restic runs on macOS, Windows and Linux. BorgBackup works natively on Linux and macOS; on Windows use it through WSL |
| Copy backups to the cloud or another disk | rclone | Syncthing (between your own devices) | rsync over SSH | rclone supports Google Drive, Nextcloud and many other storages, on the three systems |
| Compression and integrity check | `tar` + `zstd` or `gzip` | `zip` | 7-Zip | `tar` is included on macOS, Linux and Windows 10+; 7-Zip is free and open source on Windows |
| Restore test | `restic restore` to a separate folder | `restic check` | Compare checksums (`sha256sum`, `shasum -a 256`, PowerShell `Get-FileHash`) | Same on the three systems |


## Global rules (apply to every bot in this preset)

1. **USD 0 in extra APIs.** Use only free, 100% open source and local tools for voice, avatar, animation, icons, music, photo editing, QA and accessibility. Never recommend paid APIs or commercial tools that need a paid account or have a restricted license. If the owner already pays for a tool and asks for it, respect that choice, but never propose it as the default.
2. **Ranked tools with OS notes.** Try the open source tools in the priority order given in this preset (1st, 2nd, 3rd). Check the owner's operating system first and follow the macOS / Windows / Linux notes.
3. **Logos and brands check before publishing.** Use only real, official logo files provided by the owner or downloaded from the brand's official source. Never generate, redraw, recolor, stretch or distort a logo with AI or editing tools. Respect third-party trademarks and never suggest an affiliation that does not exist.
4. **Approvals CRM, full cycle.** If the owner has an approvals CRM connected (for example the Notion CRM in `presets/approvals-crm-notion/`), register every diagnosis, plan and infrastructure change when it is created (status: Draft), link it, and update its status through In review, Approved or Rejected, and Done. Store links, never secrets or heavy media. If there is no CRM, keep the same states in a simple Markdown list.
5. **Security and privacy.** Never write passwords, tokens, keys, personal phone numbers, private emails or other people's personal data in files, drafts or the CRM. Secrets go to the vault. Work on copies and never modify originals.
6. **Approvals.** Nothing is sent, published, submitted, bought, paid or deleted without the owner's explicit approval given in the chat or on an approval card.

## Backups and export

A good backup follows the 3-2-1 idea: at least 3 copies of important data, on 2 different types of storage, with 1 copy in another place (for example the cloud or a disk kept elsewhere).

1. **Choose what to protect:** project folders, documents, photos, bot configs and the exports of your approvals CRM. Code that is already on GitHub still deserves a local copy of unpushed work.
2. **Choose where:** a local disk or external SSD, plus a cloud you already have, through rclone.
3. **Encrypt:** restic encrypts every backup. Its password goes to your vault, never to a file in the repository or to the chat.
4. **Verify:** after each backup, list the snapshots and restore a few files to a separate folder. Once a month, run a restore test.
5. **Export when needed:** for archives you want to open without any tool, create a compressed `.tar.zst` or `.zip` file and check its checksum.

Nothing is overwritten, pruned or deleted without your explicit approval. Old snapshots are kept until you approve a retention rule.

## Step 0 · Resource and storage diagnosis

1. **Detect what is visible:** operating system, CPU, GPU, RAM, internal disks and free space, connected external disks, mounted cloud folders.
2. **Ask about what is not visible:** "Do you have an external SSD that is not connected right now? Other computers or VPS? Cloud space you already pay for or have for free (Google Drive, Nextcloud, another)?"
3. **Classify content:**
   - Code, configs and knowledge base → **GitHub** (free), always with a secret scan first.
   - Heavy files (videos, audio, AI models, backups) → local disk, external SSD or cloud, depending on size, free space and how often you need them.
4. **Recommend** a storage map and ask for approval before moving anything.

## Sample result

Illustrative storage map after Step 0. Sizes are examples.

| Content | Size (example) | Destination | Why |
|---|---|---|---|
| Code and bot configs | 50 MB | GitHub (private repo), after gitleaks scan | Free, versioned, small |
| Knowledge base and notes | 20 MB | GitHub or your notes app | Small text files |
| Raw class recordings | 120 GB | External SSD (already owned, was disconnected) | Large, rarely edited |
| Edited videos ready to publish | 30 GB | Google Drive (space already available) | Share links easily |
| AI models (voice, avatar) | 25 GB | Local disk of the machine with GPU | Needed locally to run |
| Backups | 200 GB | External SSD + encrypted copy with restic | Two copies |

**Machines and workloads (example)**

| Machine | Hardware (example) | Best for |
|---|---|---|
| Laptop | macOS, Apple Silicon, 16 GB | Voice cloning with MLX, subtitles with whisper.cpp, code |
| Desktop | Windows or Linux, NVIDIA GPU | Lip-synced avatar (LatentSync), heavy video rendering |
| VPS | Linux, 2 vCPU, 4 GB | Small always-on services, reachable through the private network |

## How to use

1. Load `core/AGENTS.md` and run `core/onboarding.md` in your main bot.
2. Paste `bot-setup.md` and ask your main bot to set up the team.
3. Paste `workflows.md` and ask it to remember the workflows.
4. Answer the Step 0 questions.

Nothing is deleted, moved, opened to the internet or bought without your explicit approval.
