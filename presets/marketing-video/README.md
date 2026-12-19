# Preset · Marketing and video

For people and small teams who create marketing content: scripts, reels and short videos, cloned voice, avatars, subtitles, translation and subtitles in other languages, music and sound effects, thumbnails, and a Meta Ads module.

## What it does

- **Scripts and content:** ideas, scripts in bullet points, shot lists and post copy with a call to action.
- **Video editing:** cuts silences, vertical and horizontal formats, subtitles, motion graphics and thumbnails.
- **Voice and avatar:** local voice cloning and lip-synced avatar, always on your own computer.
- **Translation and subtitles in other languages:** local transcription, `.srt` or `.ass` subtitle files, a verified translation into other languages (for example PT-BR, English or German) with a terminology review, and burned-in subtitles or a separate subtitle track, all with 100% open source tools and USD 0 in extra APIs.
- **Music and sound effects:** only free-licensed audio (CC0 or public domain), with the license noted.
- **Meta Ads module:** campaigns in draft (see also the independent preset `paid-ads-meta/`).

> **Meta Ads budget notice:** plan at least **USD 200 of investment for the testing stage alone**, before expecting good results. This is ad spend paid to Meta, not a tool cost. The bots never activate or raise a budget without your approval.

## Team of bots

| Bot | What it does | Never without your approval |
|---|---|---|
| Main bot | Receives your requests, splits the work and brings you drafts | Creates bots or connects apps |
| Marketing | Content strategy, calendar, copy for social networks and email drafts | Publishes or sends |
| Video | Scripts, editing, subtitles, voice, avatar, thumbnails | Publishes or deletes footage |
| Ads and data | Meta Ads campaigns in draft and metrics reports | Activates campaigns or changes budgets |

## Open source tools, in priority order

| Task | 1st | 2nd | 3rd | macOS / Windows / Linux notes |
|---|---|---|---|---|
| Editing, cuts, formats, audio mix | FFmpeg | Kdenlive (manual editing) | Shotcut | Same on the three systems. Hardware encoding is faster with Apple Silicon (VideoToolbox), NVIDIA/AMD on Windows and VAAPI on Linux |
| Motion graphics and animated text | HyperFrames | Motion Canvas | Manim | HyperFrames and Motion Canvas render through a browser engine plus FFmpeg; install the browser with Playwright if needed |
| Subtitles and transcription | faster-whisper | Whisper (OpenAI, open source) | whisper.cpp | faster-whisper is fast on CPU; whisper.cpp is well optimized for Apple Silicon; on NVIDIA GPUs all of them are faster with CUDA |
| Voice (Spanish, PT-BR, English) | Qwen3-TTS (MLX build on Apple Silicon; voice cloning) | **Personal or non-commercial projects:** Coqui TTS (XTTS, voice cloning; **non-commercial license**, Coqui Public Model License) | **Commercial projects:** Kokoro (Apache 2.0) or Piper (MIT); fixed voices, no cloning | Qwen3-TTS with MLX is fastest on Apple Silicon; on Windows and Linux it runs with PyTorch (GPU recommended, CPU is slower). Kokoro and Piper run well on CPU on the three systems |
| Lip-synced avatar | LatentSync 1.5 | Wav2Lip | SadTalker | LatentSync needs an NVIDIA GPU with enough VRAM; on a Mac or a CPU-only PC it is slow or not practical, so use a Linux or Windows machine with NVIDIA, or a cloud GPU you approve |
| Thumbnails, covers, photo cleanup | ImageMagick + Python (Pillow) | GIMP | Inkscape (SVG templates) | Same on the three systems. On Windows install ImageMagick and Python with Winget or Scoop |
| Screenshots and HTML/CSS templates to PNG | Playwright | Firefox in headless mode | — | On Linux run `playwright install-deps` to install the browser libraries |
| Background removal | rembg | GIMP (manual) | — | rembg downloads its model the first time; on CPU it is slower than on GPU |
| Music and sound effects | Your own CC0 / public domain library | Free Music Archive (filter by CC0) | Recorded by you | Check the license of every track and keep a note of it |
| Translation of subtitles | Local translation with the bot's own model, then a terminology review | Argos Translate (offline, open source) | LibreTranslate self-hosted (open source) | Same on the three systems. No paid translation APIs. Quality is checked line by line before use |
| Subtitle files and styling | `.srt` (most platforms) | `.ass` (styles, fonts, positions) | `.vtt` (web players) | Same on the three systems |
| Burned-in subtitles or separate track | FFmpeg (`subtitles` filter to burn in) | FFmpeg with a soft track (`mov_text` in MP4) | Sidecar `.srt` file uploaded with the video | Burning `.ass` needs FFmpeg built with libass; the official builds for macOS, Windows and Linux include it. Use fonts installed on your system |
| Icons | Lucide | Tabler Icons | Phosphor | SVG icons, free licenses |

**Voice: choose by license.** Check whether your project is personal or commercial before choosing a voice tool:

- **Personal or non-commercial use:** 1st Qwen3-TTS (voice cloning), 2nd Coqui TTS (XTTS, voice cloning). **Coqui XTTS is released under a non-commercial license**, so do not use it for commercial projects.
- **Commercial use:** Kokoro (Apache 2.0) or Piper (MIT), both open source and allowed for commercial use. They use fixed voices and do not clone your voice. Check the license of the specific Qwen3-TTS model you download before using it commercially.

Commercial tools with paid plans or restricted licenses are intentionally left out.


## Global rules (apply to every bot in this preset)

1. **USD 0 in extra APIs.** Use only free, 100% open source and local tools for voice, avatar, animation, icons, music, photo editing, QA and accessibility. Never recommend paid APIs or commercial tools that need a paid account or have a restricted license. If the owner already pays for a tool and asks for it, respect that choice, but never propose it as the default.
2. **Ranked tools with OS notes.** Try the open source tools in the priority order given in this preset (1st, 2nd, 3rd). Check the owner's operating system first and follow the macOS / Windows / Linux notes.
3. **Logos and brands check before publishing.** Use only real, official logo files provided by the owner or downloaded from the brand's official source. Never generate, redraw, recolor, stretch or distort a logo with AI or editing tools. Respect third-party trademarks and never suggest an affiliation that does not exist.
4. **Approvals CRM, full cycle.** If the owner has an approvals CRM connected (for example the Notion CRM in `presets/approvals-crm-notion/`), register every deliverable when it is created (status: Draft), link it, and update its status through In review, Approved or Rejected, and Published or Delivered. Store links, never heavy media. If there is no CRM, keep the same states in a simple Markdown list.
5. **Security and privacy.** Never write passwords, tokens, keys, personal phone numbers, private emails or other people's personal data in files, drafts or the CRM. Secrets go to the vault. Work on copies and never modify originals.
6. **Approvals.** Nothing is sent, published, submitted, bought, paid or deleted without the owner's explicit approval given in the chat or on an approval card.

## Translation and subtitles in other languages

1. **Transcribe locally:** faster-whisper (1st), Whisper open source (2nd) or whisper.cpp (3rd), on your own computer.
2. **Review the transcript:** fix names, brands and technical terms in the original language.
3. **Create the subtitle file:** `.srt` by default, or `.ass` when you need styles.
4. **Translate:** translate the reviewed subtitles into the target language (for example PT-BR, English or German), keeping the timing of each line.
5. **Verify the translation:** check terminology, tone, names and calls to action, and keep lines short and readable (about 42 characters per line, at most 2 lines). If you know the target language, or someone who does, review it before publishing.
6. **Deliver:** burned-in subtitles with FFmpeg, or a separate subtitle track or sidecar file, always working on a copy of the video.
7. Register the deliverable in the CRM as In review. Nothing is published without your approval.

## Sample result

Illustrative sample of a reel plan for a public brand (AcademiaQA). No metrics are included.

**Script (bullet points)**

- **Hook (0-3 s):** "¿Te gustaría trabajar en QA y todavía no sabés por dónde empezar?"
- **Problem (3-10 s):** many people study theory but never test a real product.
- **Solution (10-25 s):** practice on real projects, with feedback, step by step.
- **Proof (25-35 s):** only verified facts from the official page.
- **Call to action (35-40 s):** "Anotate y empezá hoy."

**Deliverables checklist**

| Deliverable | Format | Status in the CRM |
|---|---|---|
| Script | Markdown, bullet points | Approved |
| Voice draft (Qwen3-TTS, local) | Audio file in your drive (link only) | In review |
| Vertical edit with subtitles | 1080 × 1920, burned-in subtitles | Draft |
| Thumbnail | PNG, real logo from the brand kit | Draft |
| Post copy | Text with call to action | Draft |

**Logos and brands check**

- [x] Logo taken from the official brand kit.
- [x] Logo not recolored, stretched or regenerated.
- [x] No third-party trademark used in a misleading way.

## How to use

1. Load `core/AGENTS.md` and run `core/onboarding.md` in your main bot.
2. Paste `bot-setup.md` into the chat and ask your main bot to set up the team.
3. Paste `workflows.md` and ask it to remember the workflows.
4. Fill in the `[FILL: ...]` fields or answer the bot's questions.

## What you need

- Your brand kit: official logo files, colors, fonts and tone. [FILL: where your brand kit is]
- Your computer and operating system: [FILL: macOS, Windows or Linux, and whether you have an NVIDIA GPU]
- Optional: your approvals CRM.
