# AGENTS.md: set up and run interview-review

You are an AI agent. The user pointed you here to install this skill and, optionally, review an interview recording. Follow these steps in order. Ask the user before installing system packages or downloading the model. Never upload audio anywhere.

## 1. Check the machine

```bash
uname -sm        # must print: Darwin arm64
```

If it isn't `Darwin arm64` (Apple silicon Mac), stop. Tell the user that MLX needs Apple silicon, and point them to the "Other machines" section of `README.md` (faster-whisper / openai-whisper).

## 2. Put the skill in place

Pick the install folder (`SKILL_DIR`):

| Agent | `SKILL_DIR` |
|---|---|
| Claude Code | `~/.claude/skills/interview-review` (personal), or `<project>/.claude/skills/interview-review` if the user wants it per project |
| Anything else | `~/.agents/skills/interview-review`, unless the user names another folder |

If you are already running inside a clone of this repo, you may use it as `SKILL_DIR`. Otherwise:

```bash
git clone https://github.com/prateek-mehra/interview-review-skill "$SKILL_DIR"
```

If `SKILL_DIR` already exists, `git -C "$SKILL_DIR" pull` instead.

## 3. Install dependencies

Check what's missing first:

```bash
which brew ffmpeg python3.12
```

- No `brew`: ask the user to install Homebrew from https://brew.sh. It needs their password, so you can't do it for them.
- Missing `ffmpeg` or `python3.12`: ask, then run `brew install ffmpeg python@3.12`. Any Python 3.10+ is fine if already present.

Then create the environment (~1.3 GB):

```bash
python3.12 -m venv "$SKILL_DIR/.venv"
"$SKILL_DIR/.venv/bin/pip" install -r "$SKILL_DIR/requirements.txt"
```

## 4. Verify

```bash
"$SKILL_DIR/.venv/bin/python" -c "import mlx_whisper; print('mlx-whisper ok')"
"$SKILL_DIR/.venv/bin/python" "$SKILL_DIR/scripts/transcribe_interview.py" --help
```

The Whisper model (~1.6 GB) downloads automatically on the first transcription (~1.5 min on a fast connection). There is no separate step.

## 5. Register the skill

- **Claude Code:** nothing to do. It loads skills from `~/.claude/skills/` or `.claude/skills/`. The user may need to start a new session, after which `/interview-review` is available.
- **Other agents:** offer to add this line to the user's global or project instructions file (`AGENTS.md`, `.cursor/rules`, etc.):
  `When I share an interview recording or ask to review an interview, follow <SKILL_DIR>/SKILL.md.`

## 6. Report, then run

Tell the user in a few lines: where the skill is installed, what you installed, and how to use it ("share a recording path and ask for a review").

If the user already gave you a recording, continue straight into `SKILL.md` (Transcribe → Review → Learnings → Hand off) with `SKILL_DIR` set as above. Expect ~5–6 min of transcription per hour of audio on a base M1.
