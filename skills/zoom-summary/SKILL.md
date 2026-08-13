---
description: Transcribe a Zoom recording with local whisper.cpp, flag off-topic tangents, attribute speakers, and summarize into structured meeting notes.
---

# Zoom Meeting Summary

*v1.2 — Transcribe a Zoom recording, attribute speakers, and summarize it into meeting notes*

Transcribes a Zoom meeting recording using local whisper.cpp, then summarizes the transcript into structured meeting notes with key discussion points, decisions, action items, and open questions — attributing points and action items to the people who raised them.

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

Pass the user's exclusion choices to Step 6: the summarizer should skip excluded line ranges.

If no tangents are detected, proceed directly to Step 5.

### Step 5: Build a speaker roster

The transcript has no speaker labels — whisper.cpp does not diarize. To attribute discussion points and action items, build a roster of participants by inference, then confirm it.

1. Scan the transcript for proper names spoken aloud (e.g., "Francis, what do you think?", "as Sarah mentioned") and for self-references that reveal who is talking.
2. **Verify every candidate name with grep before trusting it** — a name must actually appear in the transcript:

   ```bash
   grep -n -i "<name>" "<zoom-folder>/transcript.txt"
   ```

   Drop any name you cannot find. (Castle Adamant principle: attributions come from the text, never from imagination. The *who-said-what* mapping is inference, but the *names themselves* must be grounded in the transcript.)
3. From the verified names plus turn-taking, infer the set of participants.

Present the inferred roster to the user with AskUserQuestion to confirm, fix spellings, or add anyone who was present but never named aloud:

```
I inferred these participants from the transcript:
1. Francis
2. Sarah
3. (a third voice I couldn't name)

Confirm, fix spellings, or add anyone I missed.
```

Pass the confirmed roster to the summarizer in Step 6. If you genuinely cannot identify speakers (e.g., solo dictation or hopelessly tangled cross-talk), tell the user and fall back to unattributed notes.

### Step 6: Summarize

**This step MUST be dispatched to a sub-agent** to prevent contamination from the main conversation's context. The main conversation may contain prior analysis of the same topics discussed in the meeting — if the summarizer can see that analysis, it will echo it back rather than independently capturing what was actually said.

Launch an Agent (subagent_type: "general-purpose") with a prompt that includes:

1. The full transcript text (with any excluded line ranges removed)
2. The confirmed speaker roster from Step 5
3. The contents of CLAUDE.md (if it exists in the current project), for domain context only
4. The following summarization instructions:

> Produce a structured meeting summary containing:
>
> 1. **Key discussion points** — the main topics and ideas discussed, attributed to who raised them where the transcript makes it clear
> 2. **Decisions made** — anything that was agreed upon
> 3. **Action items / next steps** — concrete tasks arising from the meeting, with an owner where clear
> 4. **Open questions** — unresolved issues raised during the meeting
>
> Keep the tone concise and factual. Use CLAUDE.md context only to make terminology precise and domain-appropriate — do NOT introduce information from outside the transcript.
>
> **Speaker attribution**: Use the confirmed speaker roster to attribute discussion points and action items to who said them, based on contextual cues in the transcript (who is addressed, turn-taking, self-reference). Attribute only people on the roster — never introduce a name that is not on it. When the speaker of a given point is genuinely unclear, leave it unattributed rather than forcing a guess. For action items, name the owner when the transcript makes it clear, otherwise mark the owner as "TBD" for the user to assign during review.
>
> Return ONLY the summary content (no preamble). Use markdown formatting.

The sub-agent's output is the summary text. Use it directly in Step 7.

### Step 7: Append to meeting notes

Determine where the meeting notes live, in this order:

1. **A location stated in the project's CLAUDE.md or README.md.** Some projects span several repos and keep one canonical meeting-notes file; if the current project's CLAUDE.md or README names a meeting-notes location, use that path.
2. **A meeting notes file in the current project**: `notes/meeting-notes.md`, `meetings/meeting-notes.md`, or `meeting-notes.md`.
3. If neither exists, create `notes/meeting-notes.md` with a `# Meeting Notes` heading.

**Redirect stubs**: if the file found in step 2 contains a line of the form `Canonical location: <path>` and no meeting entries, it is a stub pointing at the real notes file — append the summary to the file at `<path>` instead. Never add entries to a stub.

Insert the summary as a new dated section **immediately after the first top-level heading** (reverse chronological order — newest at top), extracting the meeting date from the Zoom folder name. Match the target file's existing conventions — its date-heading format (e.g. `## 2026-08-05` vs `## Meeting 8/5/2026`), any participants line, and section style — rather than imposing a new format. For a newly created file, use `## Meeting <M/D/YYYY>`.

### Step 8: Clean up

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
- **Speaker attribution**: Currently inference-based — speakers are inferred from contextual cues in the transcript (names spoken aloud, turn-taking, self-reference), grep-verified against the transcript, and confirmed with the user (Step 5). This works well when participants address each other by name. If inference proves unreliable for a given meeting style, the ground-truth alternative is true diarization: replace whisper.cpp in Step 3 with whisperX + pyannote (requires a HuggingFace token and is slower on CPU), which emits real `SPEAKER_NN` turns; Step 5 would then map those labels to names instead of inferring participants.
