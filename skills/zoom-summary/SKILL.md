---
description: Transcribe a Zoom recording with local whisper.cpp, flag off-topic tangents, and summarize into structured meeting notes.
---

# Zoom Meeting Summary

*v1.1 — Transcribe a Zoom recording and summarize it into meeting notes*

Transcribes a Zoom meeting recording using local whisper.cpp, then summarizes the transcript into structured meeting notes with key discussion points, decisions, action items, and open questions.

## Arguments

`$ARGUMENTS` can include:
- *(none)* — show a numbered list of recent Zoom recordings and ask which to transcribe
- `<number>` — select the Nth most recent Zoom recording from `~/Documents/Zoom/`

## Instructions

### Step 1: Select a recording

List recent Zoom recordings:

```bash
ls -1t ~/Documents/Zoom/ | head -15 | nl -ba
```

If `$ARGUMENTS` is a number, use it to select from the list. Otherwise, use AskUserQuestion to let the user pick (show the list as option descriptions, use meeting names as labels — present up to 4 most recent, with "Other" for older recordings).

Store the full path to the selected Zoom folder.

### Step 2: Convert audio

Find the `.m4a` file in the selected Zoom folder and convert to 16kHz mono WAV (what whisper expects):

```bash
ffmpeg -i "<path-to-m4a>" -ar 16000 -ac 1 -c:a pcm_s16le \
  -af "areverse,silenceremove=start_periods=1:start_silence=5:start_threshold=-40dB,areverse" \
  "/tmp/zoom-audio.wav" -y
```

The `silenceremove` filter trims trailing silence to prevent whisper from hallucinating repeated phrases on silent audio.

### Step 3: Transcribe

Check the audio duration first:

```bash
ffprobe -i "/tmp/zoom-audio.wav" -show_entries format=duration -v quiet -of csv="p=0"
```

Tell the user the estimated transcription time (roughly: duration in minutes / 15).

Run whisper-cli with the large-v2 model, VAD enabled, and max-context 0:

```bash
~/whisper.cpp/build/bin/whisper-cli \
  -m ~/whisper.cpp/models/ggml-large-v2.bin \
  -f /tmp/zoom-audio.wav \
  -np \
  -mc 0 \
  --vad \
  --vad-model ~/whisper.cpp/models/for-tests-silero-v6.2.0-ggml.bin \
  -otxt \
  -of "<zoom-folder>/transcript"
```

Key flags:
- **large-v2** (not v3) — v3 is prone to hallucination loops on long audio
- **`-mc 0`** — disables previous-text context, breaking the feedback loop that causes hallucination
- **`--vad`** — Voice Activity Detection skips silence, preventing hallucination on quiet segments

This saves `transcript.txt` in the Zoom recording folder alongside the audio.

Use a timeout of 600000ms (10 minutes) for the transcription command.

### Step 4: Flag off-topic tangents

Read the full transcript and segment it into topical blocks. Identify any segments that appear to be off-topic tangents — casual conversation, unrelated anecdotes, scheduling logistics, social chat, etc. — relative to the meeting's apparent substantive purpose.

For each flagged segment, note:
- A one-line description (e.g., "Discussion about weekend plans")
- The approximate line range in the transcript
- A brief quote so the user can recognize it

If tangents are found, present them as a numbered list using AskUserQuestion:

```
I found a few off-topic tangents in the transcript. Which (if any) should I exclude from the summary?

1. Discussion about restaurant recommendations (~lines 120-145)
2. Catching up about a conference trip (~lines 210-230)
3. Scheduling a separate meeting about hiring (~lines 305-315)

Enter numbers to exclude (e.g., "1, 2"), "all" to exclude all, or "none" to keep everything.
```

Be conservative — only flag segments that are clearly unrelated to the meeting's core topics. When in doubt, keep it in.

Pass the user's exclusion choices to Step 5: the summarizer should skip excluded line ranges.

If no tangents are detected, proceed directly to Step 5.

### Step 5: Summarize

**This step MUST be dispatched to a sub-agent** to prevent contamination from the main conversation's context. The main conversation may contain prior analysis of the same topics discussed in the meeting — if the summarizer can see that analysis, it will echo it back rather than independently capturing what was actually said.

Launch an Agent (subagent_type: "general-purpose") with a prompt that includes:

1. The full transcript text (with any excluded line ranges removed)
2. The contents of CLAUDE.md (if it exists in the current project), for domain context only
3. The following summarization instructions:

> Produce a structured meeting summary containing:
>
> 1. **Key discussion points** — the main topics and ideas discussed
> 2. **Decisions made** — anything that was agreed upon
> 3. **Action items / next steps** — concrete tasks arising from the meeting
> 4. **Open questions** — unresolved issues raised during the meeting
>
> Keep the tone concise and factual. Use CLAUDE.md context only to make terminology precise and domain-appropriate — do NOT introduce information from outside the transcript.
>
> **Important**: The transcript does not identify speakers. Do NOT guess or attribute statements to specific people in the discussion points. For action items, use placeholder names like "TBD" and ask the user to assign them during review.
>
> Return ONLY the summary content (no preamble). Use markdown formatting.

The sub-agent's output is the summary text. Use it directly in Step 6.

### Step 6: Append to meeting notes

Look for a meeting notes file in the current project:
1. `notes/meeting-notes.md`
2. `meeting-notes.md`

If found, insert the summary as a new `## Meeting <date>` section **immediately after the first top-level heading** (reverse chronological order — newest at top). Extract the meeting date from the Zoom folder name (format: `M/D/YYYY`).

If no meeting notes file exists, create `notes/meeting-notes.md` with a `# Meeting Notes` heading and the new entry.

### Step 7: Clean up

Remove the temporary WAV file:

```bash
rm /tmp/zoom-audio.wav
```

Report to the user:
- Where the full transcript was saved (the Zoom folder)
- Where the summary was written (the meeting notes file)
- Suggest they review and edit the summary

## Dependencies

- **whisper.cpp** — `~/whisper.cpp/build/bin/whisper-cli` with `ggml-large-v2.bin` model and Silero VAD model
- **ffmpeg** — for audio format conversion
- **Zoom local recordings** — stored in `~/Documents/Zoom/`

## Customization Points

- **Model**: Change the whisper model path for speed vs. accuracy trade-off
- **Zoom folder**: Change `~/Documents/Zoom/` if recordings are stored elsewhere
- **Meeting notes location**: The skill auto-detects; create the file where you want it
