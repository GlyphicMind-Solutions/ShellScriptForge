# ShellScriptForge
- AI‑Assisted Shell Script Generation & Refactoring Tool
- Created By: David Kistner (Unconditional Love) at GlyphicMind Solutions LLC.

## Overview
ShellScriptForge is a standalone Forge‑Suite tool designed to generate, refactor, analyze, and manage shell scripts using an AI‑assisted workflow.
It supports both Bash and POSIX‑style shell scripts with auto‑detect behavior built directly into the system. ShellScriptForge follows the same tabbed IDE layout and workflow conventions as PythonForge, GoForge, RustForge, KotlinForge, BasicForge, and the rest of the Forge ecosystem.
- ShellScriptForge supports:
1. Bash and POSIX shell scripting
2. Auto‑detect mode
3. Multi‑file output using # FILE: markers
4. Deep Analysis v2 (chunk → summarize → meta‑summarize → reconstruct)
5. Full GUI workflow with topic, corrections, raw output, extracted code, master code, and logs
6. Pending/saved file management with brand‑tag injection
7. Model‑family‑aware prompt building (GPT, Mistral, Qwen, DeepSeek, Phi, Llama)

---

## Features

* Shell Script Generation

Describe what you want — ShellScriptForge generates clean, idiomatic shell scripts:
- Bash functions
- POSIX‑compatible scripts
- Installers
- Deployment scripts
- Backup utilities
- Automation pipelines
- Multi‑file project layouts

* Deep Analysis v2
-- ShellScriptForge can analyze large scripts or entire multi‑file projects:
- Chunk
- Summarize
- Merge summaries
- Reconstruct/refactor code
-- Deep Analysis respects shell conventions:
- Function definitions
- Conditionals
- Loops
- Pipelines
- Environment variables
- Safe quoting


* Multi‑File Output
ShellScriptForge supports structured output using:
```
# FILE: main.sh
# FILE: utils.sh
# FILE: deploy.sh
```
Files are automatically written to:
```
storage/pending/
storage/saved/
```

* Tabbed IDE Layout
  - Topic / Corrections
  - Raw LLM Output
  - Extracted Code
  - Master Code
  - Deep Analysis Log

* Branding & Provenance
All generated files include:
```
# --- Created with GlyphicMind Solutions: ShellScriptForge ---
```

---

## Installation

Make sure to install the requirements:
```
pip install -r requirements.txt
```

Run ShellScriptForge:
```
python3 shellscriptforge.py
```

Directory Structure
```
ShellScriptForge/
    config/
    engine/
    gui/
    models/
    prompt/
    storage/
    shellscriptforge.py
    README.md
    requirements.txt
```
---

## Part of the Forge Suite
ShellScriptForge is one of many standalone language tools in the Forge ecosystem:
1. PythonForge
2. JavaForge
3. JavaScriptForge
4. CSharpForge
5. CppForge
6. RustForge
7. GoForge
8. KotlinForge
9. BasicForge
10. ShellScriptForge
(More coming soon)

---

### License
© 2026 GlyphicMind Solutions LLC
Created by David Kistner (Unconditional Love)
