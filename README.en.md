# wish-expand / wish-build · wish toolkit

**Wish Expand** · A prompt-expansion tool for people who want 3D HTML: one vague wish becomes a copy-ready 3D HTML production prompt.

It focuses on **3D HTML** (web 3D scenes, e.g. a Three.js single page), including but not limited to it; it is not 3D modelling. Given one vague wish, wish-expand keeps the original words and fills in essential details using built-in rules, so AI is more likely to get a usable result; other types use a general structure without forcing 3D rules. It does not advertise an exhaustive list; users are free to explore. It only produces the prompt; it does not run the target tool.

The repo also ships **wish-build** for when you want the finished piece rather than a prompt. It first applies the wish-expand rules, then actively fills in the scene, builds it, runs geometry assertions and screenshot reviews, and allows up to three repair rounds; the user only sees the final result.

> 中文版：[README.md](README.md) ｜ Steps for an AI agent: [AGENT.md](AGENT.md)

## Who it is for

- **People who want a 3D HTML scene**: want AI to build a web 3D scene but cannot describe the look, structure, interaction and acceptance
- **People reproducing a 3D web effect**: have a visual wish and want a more reliable production prompt
- **People with personal habits**: stable preferences from interactive sessions carry over after switching back to the default mode
- **People who want the finished piece**: use wish-build to get a working 3D HTML result without reading a prompt

## Features

- **Focused on 3D HTML, including but not limited to it**: no exhaustive list; other types use a general structure
- **One wish is enough**: keeps original words and fills in the conditions a 3D HTML scene needs
- **Built-in scene rules**: scene identity, focus hierarchy, light and colour, materials, physics, final touches, stability, acceptance
- **Bright, vivid defaults**: when no style is specified, prefer bright, vivid, high-contrast, slightly cartoonish looks; restraint is opt-in
- **Two modes**: automatic expansion by default, no questions; say "open layer two" to align first
- **Learns over time**: stable preferences collected during interaction are reused automatically
- **Prompt only**: no runnable project, no code execution, no model calls
- **Offline by default, no local dependencies**: no private local tools; optional web search recommends the DeepSeek official API (bring your own key); otherwise uses built-in rules and templates
- **Direct build entry**: wish-build handles active expansion, self-checks and repair; at most three rounds, with honest reporting if it still fails

## Requirements

| Item | Requirement |
|---|---|
| Host | An AI tool that supports Agent Skills (tested on DSH); wish-build also needs a host that can run the generated page and take screenshots |
| Python | 3.9+ |
| Dependencies | None; Python standard library only |
| Network | Not required by default; optional web search recommends the DeepSeek official API (bring your own key) |
| Target | Primarily 3D HTML (web 3D scenes); other types use a general structure |

In short: install it in an Agent Skills host; no extra service and no model weights needed.

## Which mode to use

| | Automatic expansion (default) | Interactive alignment |
|---|---|---|
| When | You want a prompt from one wish | You are unsure of the direction and want to align first |
| How | Just state the wish | Say "open layer two" or "interactive expansion" |
| Cost | No interruption; relies on built-in rules | A few extra turns; can correct and fill blind spots |
| Output | A ready-to-paste 3D HTML prompt | Aligned prompt plus remembered stable preferences |

## Quick start

```bash
git clone <this repo> ~/wish-expand
mkdir -p ~/.dsh/skills
ln -s ~/wish-expand/wish-expand ~/.dsh/skills/wish-expand
ln -s ~/wish-expand/wish-build ~/.dsh/skills/wish-build
```

For a prompt, give it a 3D HTML wish, for example: "Build a kids' water park with a spiral slide as the main attraction, as a 3D HTML scene with bright cartoon colors."

For the finished piece, give wish-build the same wish: it fills in the scene, builds it, self-checks, and returns only the final result after at most three repair rounds.

## Interface

| Entry | Description |
|---|---|
| `SKILL.md` | Rules and main flow |
| `references/expand_templates.md` | 3D HTML template + general structure |
| `scripts/validate_output.py` | Validate output structure and hard rules |
| `scripts/prefs.py` | View / update local preferences |
| `wish-build/SKILL.md` | Direct build flow: plan → build/expand → hard checks → visual review → at most three rounds |
| `wish-build/references/selfcheck.md` | Geometry assertions, scene labels and colour/detail review templates |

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
wish-expand/references/      3D HTML template, interactive protocol, preference rules, FAQ
wish-expand/scripts/         validation and preference scripts
wish-expand/schema/          output and preference schemas
wish-expand/tests/           hard-rule / structure tests
wish-build/SKILL.md          direct build flow (vivid, active expansion, self-check)
wish-build/references/       geometry assertions, scene labels, visual review
```

## Boundaries

- Focused on 3D HTML (web 3D scenes), including but not limited to it; not 3D modelling. Other types use a general structure, with no exhaustive list.
- Produces a prompt only; does not execute the target tool or decide for the user.
- Original words first; only necessary information is added, without changing the goal or inventing requirements.
- Offline by default; no local search tools; optional web search recommends the DeepSeek official API; uses built-in rules without credentials; no fabricated sources or statistics.
- Preferences live in one local JSONL file; moving machines means moving that file.
- Tests cover structure and hard rules only, not semantic output quality.
- wish-build currently covers single-file Three.js 3D HTML only; a host without browser/screenshot capability cannot claim that self-checks passed.
- The old wish-build version with four gates and an independent judge overlapped with the runner engine and is retired; the new one does not create projects or rebuild the runner.

---

Author: MarkMa84 (China) · https://github.com/MarkMa84

License: Apache-2.0 (see [LICENSE](LICENSE))
