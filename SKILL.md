---
name: interview-review
description: Review a recorded job interview. Transcribes the audio locally with mlx-whisper on Apple silicon, then writes a timestamped review (strengths, weaknesses, ideal answers to each question, next steps) and a short shareable learnings entry. Use when the user shares an interview recording (mp3/m4a/wav) or asks to analyse, review or learn from a past interview.
---

# Interview review

Audio in. Out come a private transcript and review, plus a short learnings entry the user can keep or share.

`SKILL_DIR` below means the folder this `SKILL.md` is in.

## Privacy rules

- Write everything to `interviews/<slug>/` in the user's current project (or a folder they name). If that project is a git repo, add `interviews/` to `.gitignore` before writing, and confirm with `git status` that it never gets staged.
- The shareable learnings entry never names the company, round, date, interviewer or the candidate's employer, and never includes internal project details or metrics. Paraphrase the questions and write the ideal answers in your own words.
- Transcription runs only on this machine. Never upload the audio to a third-party service.

## 1. Set up (once per machine)

Requires an Apple silicon Mac. Check `which ffmpeg` and `"$SKILL_DIR/.venv/bin/python" -c "import mlx_whisper"`. If either is missing, ask before installing:

```bash
brew install ffmpeg python@3.12
python3.12 -m venv "$SKILL_DIR/.venv"
"$SKILL_DIR/.venv/bin/pip" install -r "$SKILL_DIR/requirements.txt"
```

The first transcription downloads `whisper-large-v3-turbo` (~1.6 GB) into the Hugging Face cache.

## 2. Transcribe

- Get the recording path from the user.
- Pick a slug: lowercase company and round, e.g. `acme-r1`.
- Run in the background. An hour of audio takes ~5–6 min on a base M1, plus ~1.5 min for the one-time model download:

```bash
"$SKILL_DIR/.venv/bin/python" "$SKILL_DIR/scripts/transcribe_interview.py" "<audio path>" <slug> --out interviews
```

The script writes `interviews/<slug>/transcript.txt` (one `[hh:mm:ss]` line per segment) and `transcript.json`. Speakers aren't labelled. Infer interviewer vs. candidate from questions vs. answers. Leading `Thank you.` lines are Whisper hallucinations over silence; ignore them. If the transcript loops or is mostly garbage, report it rather than reviewing it.

## 3. Review → `interviews/<slug>/REVIEW.md`

Read the whole transcript, then write:

1. **Summary table:** role/panel, format and time split, what was expected vs. asked, the problem(s), and the transcript source. Mark anything unknown as unknown.
2. **Strengths:** only what the candidate actually said, each with a timestamp.
3. **Weaknesses:** ranked by how much they cost. Include behaviour as well as content: opting out of a question, long silences, missing structure, needing prompts.
4. **Learnings:** for each weakness, the ideal answer.
   - For system design, include a structured opening (requirements → entities → APIs → high-level design → deep dives), the correct entities/schema, APIs, and the key mechanism (with SQL or code).
   - For coding, include the optimal approach, its complexity, and the edge cases that were missed.
   - Always add an *Asked → Ideal answer* table.
   - For project questions, give a tighter way to tell the story, with numbers.
5. **Next steps:** what to practise.

Base judgements on the transcript. Don't credit or blame things that were never discussed. Cite timestamps so the user can replay the moment.

## 4. Shareable learnings → `interviews/LEARNINGS.md`

Prepend one entry per interview, newest first:

- A heading naming the problem only (e.g. "Design a movie-ticket booking service").
- A one-line format note.
- **Top 3 fixes.**
- An *Asked / Ideal answer* table.
- Short code blocks for the schema, APIs or the key mechanism.

Keep it minimal and signal-heavy, and apply the privacy rules. If the user keeps notes elsewhere (a study guide, a website, a wiki), ask whether to add the entry there instead, matching that file's existing style.

## 5. Hand off

Summarise the top strengths and weaknesses for the user, and link `REVIEW.md` and `LEARNINGS.md`. Don't commit or publish anything without asking.
