# Expand · wish expansion

**Expand** turns a one-line 3D HTML wish into a ready-to-paste prompt. It only does the priming: subject, entrance, scene and acceptance points, then hands the prompt to the model to execute.

> Chinese: [README.md](README.md) ｜ Steps for an AI agent: [AGENT.md](AGENT.md)

## Who it is for

- Cloud or strong models: use the Expand prompt to generate, for better stability
- Local or weaker models: take the prompt and execute; no extra build workflow
- Prompt-only users: directly get a paste-ready prompt

## Features

- **Prompt only**: no browser, no HTML, no target-tool execution
- **Subject first**: break down the subject, then add scene support; subject in detail, scene support just recognizable
- **Physical floor in the prompt**: support, connection, shared axis, paths and collisions stay as prompt constraints, not a separate verification system
- **No plan file**: no fixed-section plan, no mandatory `__WISH_AUDIT__`, no mandatory multi-view shots
- **Rules bundled**: full Expand rules, templates and scripts ship with the skill
- **Bright, vivid defaults**: when no style is specified, prefer bright, vivid, high-contrast, slightly cartoonish looks

## Requirements

| Item | Requirement |
|---|---|
| Host | An AI tool that supports Agent Skills (tested on DSH) |
| Execution | No browser or code execution environment needed |
| Python (optional) | 3.9+; needed only for local validation/preference scripts |
| Target | Single-file Three.js 3D HTML currently |

## Quick start

```bash
git clone <this repo> ~/wish-expand
mkdir -p ~/.dsh/skills
ln -s ~/wish-expand/expand ~/.dsh/skills/expand
```

> Build a kids' water park with a spiral slide as the main attraction, as a 3D HTML scene with bright cartoon colors; give me the prompt.

## Interface

| Entry | Description |
|---|---|
| `expand/SKILL.md` | Expand entry: prompt only |
| `expand/references/expand/SKILL.md` | Full Expand rules |
| `expand/references/expand/references/` | Expansion templates, detail, interaction and preference rules |
| `expand/references/expand/scripts/validate_output.py` | Optional prompt-output structure validation |
| `expand/references/expand/scripts/prefs.py` | View/update local preferences |

## Configuration

| Variable | Default | Description |
|---|---|---|
| `WISH_EXPAND_PREFS` | `~/.wish-expand/preferences.jsonl` | Local preference file for Expand (legacy-compatible path) |

Preferences stay on this machine; no upload and no service.

## Layout

```
README.md / README.en.md            documentation (Chinese / English)
AGENT.md                            steps for an AI agent to reproduce and maintain
expand/SKILL.md                     Expand entry: prompt only
expand/references/expand/           full expansion rules, templates, scripts and tests
expand/tests/                       structure tests
```

## Boundaries

- Currently single-file Three.js 3D HTML only; user-specified technology/format/existing entry takes priority.
- Prompt only: no target-tool execution, no formal project, no runner flow.
- `expand-plus` / build-light is retired. Experiment: for local models, the expand priming is enough; extra build and self-check rules slowed and distracted generation.
- Tests cover structure and hard rules, not semantic output quality.

---

Author: MarkMa84 (China) · https://github.com/MarkMa84

License: Apache-2.0 (see [LICENSE](LICENSE))
