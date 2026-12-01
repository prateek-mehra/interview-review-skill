# interview-review

An agent skill that turns a recorded job interview into an honest, timestamped review: what went well, what cost you, and the ideal answer to every question you were asked.

Transcription runs **locally** on your Mac with [mlx-whisper](https://github.com/ml-explore/mlx-examples/tree/main/whisper), so the recording never leaves your machine.

> [!TIP]
> **Quickest setup: let your agent do it.** Paste this into Claude Code, Codex, Cursor or any agent that can run shell commands:
>
> ```
> Follow https://github.com/prateek-mehra/interview-review-skill/blob/main/AGENTS.md to set up the interview-review skill.
> ```
>
> The agent checks your Mac, installs the skill and its dependencies (asking first), verifies everything, and registers the skill. Add *"then review ~/Downloads/round1.mp3"* to go straight into a review.

## What you get

For each interview, in `interviews/<slug>/`:

| File | Contents |
|---|---|
| `transcript.txt` | Full transcript, one `[hh:mm:ss]` line per segment |
| `transcript.json` | Raw segments with start/end times |
| `REVIEW.md` | Summary table · strengths · weaknesses ranked by cost · ideal answers (schema, APIs, code, *Asked → Ideal answer* table) · next steps |

Plus `interviews/LEARNINGS.md`: a short entry per interview (top 3 fixes and ideal answers) with no company, interviewer or employer details, so you can keep or share it.

## Requirements

| | |
|---|---|
| Machine | **Apple silicon Mac** (M1 or later). MLX does not run on Intel Macs, Linux or Windows; see [Other machines](#other-machines). |
| Memory | Tested on a base **M1 with 8 GB** unified memory |
| Disk | ~1.6 GB for the Whisper model (Hugging Face cache) + ~1.3 GB for the Python environment |
| Software | [Homebrew](https://brew.sh), `ffmpeg`, Python 3.10+ (3.12 recommended) |
| Network | Only for the one-time install and model download |
| Agent | Any agent that can read a Markdown skill file and run shell commands (Claude Code, Codex, Cursor, etc.) |

## Transcription time

Measured on a base M1 MacBook (8 GB), model `whisper-large-v3-turbo`:

| Recording | Model download (first run only) | Transcription | Total |
|---|---|---|---|
| 66 min (mp3) | 1 min 28 s | 5 min 42 s | **7 min 21 s** |

That's about **11× faster than real time**. Roughly:

| Interview length | Transcription (model already downloaded) |
|---|---|
| 30 min | ~2.5–3 min |
| 45 min | ~4 min |
| 60 min | ~5–5.5 min |
| 90 min | ~8 min |

Times for other lengths are scaled from the measured run. Newer chips (M2/M3/M4, Pro/Max) should be faster. Reading the transcript and writing the review takes the agent a few more minutes.

## Install

Easiest: point your agent at [`AGENTS.md`](AGENTS.md) (see the tip above). To do it by hand:

### 1. Get the skill

**Claude Code** (personal skill, available in every project):

```bash
git clone https://github.com/prateek-mehra/interview-review-skill ~/.claude/skills/interview-review
```

Or as a project skill, shared with a repo: clone into `<project>/.claude/skills/interview-review`.

**Other agents:** clone anywhere and point your agent at `SKILL.md`. For example, add to `AGENTS.md`:
"When I share an interview recording, follow `<path>/interview-review/SKILL.md`."

### 2. Set up transcription (once)

```bash
brew install ffmpeg python@3.12
cd ~/.claude/skills/interview-review        # or wherever you cloned it
python3.12 -m venv .venv
.venv/bin/pip install -r requirements.txt
```

The agent will offer to run these steps itself if they're missing.

## Use

In your agent, from the folder where you keep notes:

> Review my interview: ~/Downloads/round1.mp3

or, in Claude Code, `/interview-review` and the file path.

The agent transcribes the recording in the background, reads it end to end, writes `REVIEW.md` and the `LEARNINGS.md` entry, and summarises the results. It will not commit or publish anything without asking.

**Transcribe only**, without an agent:

```bash
~/.claude/skills/interview-review/.venv/bin/python \
  ~/.claude/skills/interview-review/scripts/transcribe_interview.py \
  ~/Downloads/round1.mp3 company-r1 --out interviews
```

Options: `--model` (any `mlx-community/whisper-*` repo; smaller is faster but less accurate) and `--language` (default `en`). Any format ffmpeg reads works: mp3, m4a, wav, mp4, webm.

## Privacy

- Audio is transcribed on-device. Only the model download touches the network.
- If you run it inside a git repo, add `interviews/` to `.gitignore`. The skill tells the agent to do this and to check `git status` before any commit.
- Ideal answers are written by the agent, not copied from the interviewer.
- Make sure you're allowed to record your interviews where you live and under the company's policy.

## Limitations

- Speakers aren't labelled. The agent infers interviewer vs. candidate from context, which works well for 1:1 interviews. Panel interviews are harder.
- Whisper can garble names and jargon, and may print "Thank you." over long silences. The script's technical prompt reduces the first problem; edit `PROMPT` in the script for non-engineering roles.
- The review is only as good as the audio. Record both sides, e.g. system audio plus mic.

## Other machines

On Intel Macs, Linux or Windows, swap the transcription step for [`faster-whisper`](https://github.com/SYSTRAN/faster-whisper) (CPU or NVIDIA GPU) or [`openai-whisper`](https://github.com/openai/whisper). Output `[hh:mm:ss] text` lines to the same `transcript.txt` path, and the rest of the skill works unchanged. Expect slower runs without a GPU.

## Layout

```
AGENTS.md                     # agent-driven setup: check, install, verify, register
SKILL.md                      # instructions the agent follows for each review
scripts/transcribe_interview.py
requirements.txt
```

## License

MIT
