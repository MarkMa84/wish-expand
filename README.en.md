# wish-build · wish to finished piece

**Wish Build** · One 3D HTML wish, one entry with two paths: when you only want a prompt, it expands the wish and hands you the prompt; when you want the finished piece or a sturdy structure, it continues with active scene expansion, self-checks and repair until it delivers a working result.

> Chinese: [README.md](README.md) ｜ Steps for an AI agent: [AGENT.md](AGENT.md)

## Who it is for

- **Prompt first**: you don't need the finished piece yet, or you want to feed the prompt into another tool
- **Finished piece now**: no prompt or process, just a working 3D HTML result
- **Structure matters**: you want floating parts, clipping, misaligned axes and empty scenes caught by geometry checks and screenshot review
- **Personal habits**: prompt mode reuses the expansion rules and local preferences

## Features

- **One entry, two modes**: prompt mode by default; build mode when you explicitly want the finished piece. No second skill to pair with.
- **Expansion rules bundled**: the former wish-expand rules and templates now live in `wish-build/references/expand/`; no dependency on another skill being loaded.
- **Active scene expansion**: build mode adds background, surroundings, visitors/crowds, supporting facilities and low-weight environment elements instead of waiting for every item to be named.
- **Structure checked first**: geometry assertions cover supports, connections, shared axes, path endpoints and collisions; visual review follows.
- **Bright, vivid defaults**: when no style is specified, prefer bright, vivid, high-contrast, slightly cartoonish looks; restraint is opt-in.
- **At most three rounds**: one check → fix → re-check cycle is one round; if the limit is reached, remaining issues are reported honestly.
- **Prompt mode does not execute**: it outputs a prompt only; no HTML and no browser.

## Requirements

| Item | Requirement |
|---|---|
| Host | An AI tool that supports Agent Skills (tested on DSH) |
| Prompt mode | No browser or execution environment needed |
| Build mode | Host must be able to edit files, open the generated page in a browser, take screenshots, and read console/resource errors |
| Python (optional) | 3.9+; needed only for the local validation/preference scripts in prompt mode |
| Target | Single-file Three.js 3D HTML currently |

## Choosing a mode

| | Prompt mode (default) | Build mode |
|---|---|---|
| When | You only want a prompt / will generate elsewhere | You want the finished piece / direct build / sturdy structure |
| What happens | Expand the wish and output a prompt (plus a checklist if needed) | After the same expansion, add scenes, build, run geometry assertions and visual review |
| Output | Prompt | Single-file HTML + final screenshots |
| Cost | Low, no execution | Several build/screenshot rounds; three rounds by default |

Say "give me a prompt / expand / prompt only" for prompt mode; say "make the finished piece / build it / it must open / structure must be solid" for build mode. With no explicit request for a finished piece, prompt mode is the default and the skill does not interrupt to ask.

## Quick start

```bash
git clone <this repo> ~/wish-expand
mkdir -p ~/.dsh/skills
ln -s ~/wish-expand/wish-build ~/.dsh/skills/wish-build
```

Prompt only:

> Build a kids' water park with a spiral slide as the main attraction, as a 3D HTML scene with bright cartoon colors; give me the prompt.

Finished piece:

> Build a kids' water park with a spiral slide as the main attraction, as a 3D HTML scene with bright cartoon colors; make the finished piece and keep the structure solid.

## Interface

| Entry | Description |
|---|---|
| `SKILL.md` | Single entry: mode switch + prompt stage + build flow |
| `references/expand/SKILL.md` | Full former wish-expand rules, bundled |
| `references/expand/references/` | Expansion templates, detail review, interaction and preference rules |
| `references/selfcheck.md` | Geometry assertions, scene labels and colour/detail review for build mode |
| `references/expand/scripts/validate_output.py` | Optional prompt-output structure validation |
| `references/expand/scripts/prefs.py` | View/update local prompt-mode preferences |

## Configuration

| Variable | Default | Description |
|---|---|---|
| `WISH_EXPAND_PREFS` | `~/.wish-expand/preferences.jsonl` | Local preference file for prompt mode |

Preferences stay on this machine; no upload and no service. Build mode does not depend on that file.

## Layout

```
README.md / README.en.md            documentation (Chinese / English)
AGENT.md                            steps for an AI agent to reproduce and maintain
wish-build/SKILL.md                 single entry: mode switch + prompt stage + build flow
wish-build/references/expand/       former wish-expand rules, templates, scripts and tests
wish-build/references/selfcheck.md  build self-check reference
wish-build/tests/                   structure tests
```

## Boundaries

- Currently single-file Three.js 3D HTML only; user-specified technology/format/existing entry takes priority.
- Prompt mode produces a prompt only; build mode does not create formal projects or enter the runner flow.
- The former standalone wish-expand skill is merged into this skill and is no longer maintained separately; do not rely on pairing two skills.
- The old wish-build version with four gates and an independent judge overlapped with the runner engine and is retired.
- A host without browser/screenshot capability must not claim build self-checks passed.
- Structural defects are caught by assertions; colour/detail improve through visual review; final aesthetics still require a human eye.
- Tests cover structure and hard rules, not semantic output quality.

---

Author: MarkMa84 (China) · https://github.com/MarkMa84

License: Apache-2.0 (see [LICENSE](LICENSE))
