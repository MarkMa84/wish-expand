# Expand / Expand Plus · wish expansion and build

**Expand** turns a one-line 3D HTML wish into a ready-to-paste prompt. **Expand Plus** appends a light build-light card after that prompt for local or weaker models that need a little scaffolding.

> Chinese: [README.md](README.md) ｜ Steps for an AI agent: [AGENT.md](AGENT.md)

## Which one

| | Expand | Expand Plus |
|---|---|---|
| For | Cloud/strong models, or prompt-only use | Local/weaker models, or builds that need scaffolding |
| What it does | Expands the wish into a prompt only | Expands first, appends build-light, then builds |
| Output | Prompt | Single-file HTML (+ final screenshot if available) |
| Cost | Low, no execution | Light execution; default screenshot when a browser is available, no fixed round count |
| Rules | Full expand rules | The same expand rules + a one-page build-light floor card |

**No smart routing.** Ship two separate skills and let the user choose by model and scenario: cloud uses `expand` and then executes on its own; local uses `expand-plus`. Clearer than letting a skill guess model capability.

## Features

- **Guard the floor, not the ceiling**: Expand clarifies subject, entrance and scene priming; Expand Plus only adds "opens, complete subject, entrance visible in the default view, no obvious physical defects".
- **No plan file**: no fixed subject checklist, no mandatory `window.__WISH_AUDIT__`, no mandatory multi-view shots, no fixed round count.
- **Verify when useful**: take a default screenshot when a browser is available; without one, deliver an unverified draft and say so rather than claiming checks passed.
- **Rules bundled**: the full Expand rules, templates and scripts ship inside both skills; no second skill needs to be loaded.
- **Bright, vivid defaults**: when no style is specified, prefer bright, vivid, high-contrast, slightly cartoonish looks.

## Requirements

| Item | Requirement |
|---|---|
| Host | An AI tool that supports Agent Skills (tested on DSH) |
| Expand | No browser or execution environment needed |
| Expand Plus | Host needs to edit files; a browser/screenshot helps, but without it deliver an unverified draft and say so |
| Python (optional) | 3.9+; needed only for the local validation/preference scripts in Expand |
| Target | Single-file Three.js 3D HTML currently |

## Quick start

```bash
git clone <this repo> ~/wish-expand
mkdir -p ~/.dsh/skills
ln -s ~/wish-expand/expand ~/.dsh/skills/expand
ln -s ~/wish-expand/expand-plus ~/.dsh/skills/expand-plus
```

Prompt only (cloud model):

> Build a kids' water park with a spiral slide as the main attraction, as a 3D HTML scene with bright cartoon colors; give me the prompt.

Finished piece (local model):

> Build a kids' water park with a spiral slide as the main attraction, as a 3D HTML scene with bright cartoon colors; make the finished piece and keep the structure solid.

## Interface

| Entry | Description |
|---|---|
| `expand/SKILL.md` | Expand: prompt-only entry |
| `expand-plus/SKILL.md` | Expand Plus: expand → build-light entry |
| `expand/references/expand/SKILL.md` | Full Expand rules (Expand Plus also bundles a copy) |
| `expand-plus/references/expand/` | Full Expand rules bundled with Expand Plus |
| `expand-plus/references/selfcheck.md` | Optional structure self-check reference; not read by default |
| `expand/references/expand/scripts/validate_output.py` | Optional prompt-output structure validation |
| `expand/references/expand/scripts/prefs.py` | View/update local Expand preferences |

## Configuration

| Variable | Default | Description |
|---|---|---|
| `WISH_EXPAND_PREFS` | `~/.wish-expand/preferences.jsonl` | Local preference file for Expand (legacy-compatible path) |

Preferences stay on this machine; no upload and no service. Expand Plus does not depend on that file.

## Layout

```
README.md / README.en.md            documentation (Chinese / English)
AGENT.md                            steps for an AI agent to reproduce and maintain
expand/SKILL.md                     Expand entry: prompt only
expand/references/expand/           full expansion rules, templates, scripts and tests
expand-plus/SKILL.md                Expand Plus entry: expand + build-light
expand-plus/references/expand/      bundled full Expand rules
expand-plus/references/selfcheck.md optional structure self-check reference
expand-plus/tests/                  structure tests for both skills
```

## Boundaries

- Currently single-file Three.js 3D HTML only; user-specified technology/format/existing entry takes priority.
- Expand produces a prompt only; Expand Plus does not create formal projects or enter the runner flow.
- The former standalone `wish-expand` skill is merged into `expand` / `expand-plus` and is no longer maintained separately.
- The old `wish-build` version with four gates and an independent judge overlapped with the runner engine and is retired.
- Without browser/screenshot capability, Expand Plus must not claim checks passed; deliver an unverified draft and say so.
- No fixed geometry assertions by default; use `expand-plus/references/selfcheck.md` only when the user explicitly asks for a structure check.
- Tests cover structure and hard rules, not semantic output quality.

---

Author: MarkMa84 (China) · https://github.com/MarkMa84

License: Apache-2.0 (see [LICENSE](LICENSE))
