# Workflows · Marketing and video

## 1. From idea to published video

1. Marketing proposes 3 ideas with the goal of each one. Each idea is registered in the CRM as Draft, if a CRM is connected.
2. I choose one.
3. Video writes the script in bullet points.
4. I record, or approve the voice and avatar draft if I use one (local tools, in priority order).
5. Video edits a copy: cuts long silences, adds subtitles, music with a free license, and cover.
6. Marketing writes the post copy and the call to action.
7. Logos and brands check (see workflow 5). Status in the CRM: In review.
8. I review everything and approve. Only then is it published, by me or with my approval. Status in the CRM: Approved, then Published.

## 2. Monthly content calendar

1. Marketing reviews last month's results (only verified data).
2. It proposes a calendar with dates, formats and topics.
3. I approve or adjust it.
4. Each piece follows workflow 1.

## 3. Voice and avatar (local)

1. Check my computer: operating system, GPU, disk space.
2. Propose the tool in priority order that fits my computer, and say honestly if it will be slow (for example LatentSync without an NVIDIA GPU).
3. Generate a short sample first and show it to me.
4. Only after I approve the sample, generate the full audio or video, working on copies.

## 4. Meta Ads campaign in draft

1. Ads and data asks: goal, audience, budget cap, dates and creatives.
2. It reminds me that testing alone needs at least USD 200 of investment before expecting good results.
3. It prepares the campaign in draft with copy variants.
4. It fills in the checklist: when to test, when to pause, when to scale.
5. I approve. Activation is done by me or with my explicit approval.

## 5. Logos and brands check (before every publication)

1. Is every logo the official file from the brand kit or the official source?
2. Is any logo generated, redrawn, recolored, stretched or distorted? If yes, replace it.
3. Are third-party trademarks used correctly, without suggesting an affiliation that does not exist?
4. Are music and sound effects free-licensed, with the license noted?
5. Record the result of the check in the CRM or in the piece's notes.

## 6. Weekly report

1. Ads and data reads results in read-only mode.
2. It writes a short report: reach, engagement, clicks, cost and results, plus one recommendation.
3. It marks any data it could not verify.

## 7. Translation and subtitles in other languages

1. Ask me the target languages (for example PT-BR, English or German) and whether I want burned-in subtitles or a separate track.
2. Video transcribes the video locally with faster-whisper, Whisper (open source) or whisper.cpp, according to my computer.
3. I review the transcript in the original language, or Video shows me the doubtful words.
4. Video creates the `.srt` (or `.ass`) file and translates it, keeping the timing.
5. Terminology review: names, brands, technical terms, tone and calls to action, with short readable lines. Lines that could not be verified are marked.
6. Video renders a copy with burned-in subtitles or adds a separate subtitle track with FFmpeg, and shows me a short sample first.
7. Status in the CRM: In review. Nothing is published without my approval.

## Optional routines

- Every Monday morning: weekly report of content and ads, read-only.
- First day of the month: draft of next month's calendar.

## Example requests

- "Write three copy options for a reel about [FILL: topic], in draft."
- "Plan a 30-second video script about [FILL: topic], in bullet points."
- "Make a local voice sample with my cloned voice for this script, and show it to me."
- "Prepare a Meta Ads campaign draft for [FILL: goal], with a budget cap of [FILL: amount]."
- "Show me last week's results, without changing anything."
- "Translate the subtitles of this video to PT-BR and English, and give me the `.srt` files and a copy with burned-in subtitles."
