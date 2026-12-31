# wish-expand

**Wish Expand** · A prompt-expansion tool for people who are new to AI: one vague wish becomes a copy-ready prompt.

Many people get stuck at the first step with AI: they do not know what input it accepts or what conditions make a good result more likely. A vague wish handed straight to AI often produces vague output, and learning by trial and error is slow. wish-expand keeps the user's original words and, following public general practice, expands the wish within clear boundaries into a prompt that AI can understand and execute more reliably. It only produces the prompt; it does not run the target tool.

> 中文版：[README.md](README.md) ｜ Steps for an AI agent: [AGENT.md](AGENT.md)

## Who it is for

- **New to AI**: not sure what format or conditions to give AI, just wants the wish made clear
- **Image / code / model testing**: one structure for all three, with output ready to paste
- **Has personal habits**: stable preferences from interactive sessions carry over after switching back to the default mode

## Features

- **One wish is enough**: keeps the original words and fills in the conditions AI needs
- **Three task types**: image / code / model testing, each with its own expansion structure
- **Bounded expansion**: does not change the goal or invent requirements
- **Automatic model adaptation**: different wording for local and cloud models; users do not need to learn the difference
- **Two modes**: automatic expansion by default, no questions; say "open layer two" when you want to align direction first
- **Learns over time**: stable preferences collected during interaction are reused automatically
- **Prompt only**: does not execute the target tool

## Requirements

| Item | Requirement |
|---|---|
| Host | An AI tool that supports Agent Skills (tested on DSH) |
| Python | 3.9+ |
| Dependencies | None; Python standard library only |
| Model | Local or cloud; selected automatically |

In short: install it in an Agent Skills host; no extra service and no model weights needed.

## Which mode to use

| | Automatic expansion (default) | Interactive alignment |
|---|---|---|
| When | You want a prompt from one wish | You are unsure of the direction and want to align first |
| How | Just state the wish | Say "open layer two" or "interactive expansion" |
| Cost | No interruption; relies on general practice | A few extra turns; can correct and fill blind spots |
| Output | A ready-to-paste prompt | Aligned prompt plus remembered stable preferences |

## Quick start

```bash
git clone <this repo> ~/wish-expand
mkdir -p ~/.dsh/skills
ln -s ~/wish-expand/wish-expand ~/.dsh/skills/wish-expand
```

Then give the AI a wish, for example: "Draw a rainy-night convenience store, miniature-model look."

## Interface

| Entry | Description |
|---|---|
| `SKILL.md` | Rules and main flow |
| `references/` | Expansion templates, preference protocol, model profiles |
| `scripts/validate_output.py` | Validate output structure and hard rules |
| `scripts/prefs.py` | View / update local preferences |

## Configuration

| Variable | Default | Description |
|---|---|---|
| `WISH_EXPAND_PREFS` | `~/.wish-expand/preferences.jsonl` | Local preference file |

Preferences stay on this machine; no upload and no service.

## Layout

```
README.md / README.en.md     documentation (Chinese / English)
AGENT.md                     steps for an AI agent to reproduce and maintain
wish-expand/SKILL.md         main rules
wish-expand/references/      templates, preference protocol, model profiles
wish-expand/scripts/         validation and preference scripts
wish-expand/schema/          output and preference schemas
wish-expand/tests/           hard-rule / structure tests
```

## Boundaries

- Produces a prompt only; does not execute the target tool or decide for the user.
- Original words first; only necessary information is added, without changing the goal or inventing requirements.
- The model tier is detected automatically; when uncertain, it takes the conservative path and does not ask the user whether they are local or cloud.
- Preferences live in one local JSONL file; moving machines means moving that file.
- Tests cover structure and hard rules only, not semantic output quality.

---

Author: MarkMa84 (China) · https://github.com/MarkMa84

License: Apache-2.0 (see [LICENSE](LICENSE))
