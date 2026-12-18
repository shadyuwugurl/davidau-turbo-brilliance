# DavidAU Turbo-Brilliance Reasoning System

**Packaged chat templates + Grok skill + helper tools** for the DavidAU "Turbo-Brilliance" custom reasoning / instruct mode system.

**Original author:** David Belton (DavidAU)  
**Source models / cards:** See links in the templates and https://huggingface.co/DavidAU  

This repo packages the large Jinja2 chat templates that implement:

- Multiple specialized reasoning modes (`omni`, `deeptree`, `hyper`, `socrates`, `logic`, `einstein`, `spoon`, etc.)
- Persona constructs (House, Musk, Stark, Vader, Joker, Quinn, Curie, PKD, Neo, Matlock, etc.)
- "Supers" multi-persona engines (`brainstorm`, `business`, `coder`, `comedy`, `story`, `teacher`, `007`)
- Dynamic AGI hybrid constructs (`agi-teacher-coder`, `agi-musk-curie`, `agi-stark-musk-coder`, etc.)
- Help menu, effort levels (`xhigh` / `high` / `medium` / `low` / `off`), instruct vs reasoning toggles
- Support for vision/video placeholders and tool calling in several template variants

## Attribution & License Note

The core system prompts, mode logic, and persona definitions are **Copyright David Belton (DavidAU) 2026**.  
All rights reserved by the original author. Contact the author for permissions / commercial use / modifications.

This packaging is provided for personal, research, and educational use with the templates the user already possessed.  
Always credit DavidAU and link back to the model cards on Hugging Face.

## What's in the box

```
templates/                  # The original Jinja chat templates
  chat_template.jinja
  chat_template-2.jinja
  chat_template-3.jinja
  chat_template-4.jinja

skill/                      # Grok-compatible skill
  SKILL.md

scripts/                    # Helper scripts
  list_modes.py

mcp/                        # Lightweight MCP-style tool server sketch
  README.md
  server.py

references/
  modes.md                  # Human-readable mode list + short descriptions
```

## Quick start – using the templates

These are drop-in (or near drop-in) chat templates for:

- llama.cpp / llama-server
- vLLM
- Ollama (with custom Modelfile)
- Other engines that accept Jinja2 chat templates

Typical usage pattern in the user message:

```
{REASON:house} Diagnose this rare presentation...
```

or

```
{REASON:agi-musk-curie} Design a practical fusion approach that could be prototyped this decade.
```

or

```
{REASON:help}
```

See the help system prompt inside any of the templates for the full interactive menu and recommended practices (new chat per mode switch, higher quant, regen once, etc.).

## Grok skill

See `skill/SKILL.md`.  
It gives the agent knowledge of the mode system, the help menu, and how to recommend / activate the right construct for a task.

## MCP / tool server

See `mcp/`.  
A minimal Python example that can expose `list_modes` and `get_mode_description` style tools.  
Extend it to actually render the full system prompt for a chosen mode if you want full local injection.

## Recommended next steps

1. Star / watch the original DavidAU models on HF.
2. For production use, prefer the highest available quant of the matching model.
3. Use a fresh chat when switching major modes.
4. If you improve the packaging, open a PR or fork and keep the attribution.

---

Built and pushed for the user who already had the templates.  
Not affiliated with DavidAU / Team DavidAU.  
Use responsibly.
