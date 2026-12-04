# scripty — language notes

```text
data/ai/skills/
├─ README.md · CONFIG.md · skills.md
├─ optimizy/SKILL.md                   level orchestrator
├─ jsony/SKILL.md · jsony/export-surface.md
├─ validaty/SKILL.md · updaty/SKILL.md
└─ optimizy/levels-detail.md      ✗    merged into optimizy/SKILL.md
├─ data/ai/skills/scripty/languages.md  ★ YOU
See also: ↑ data/content/json.md · → frontend.md#1318 · → ../../../../../../contract.md#the-floor
```

Parse-only commands and the defects a parser cannot see. Run what is installed;
record every missing tool as `skipped`, never as clean.

## sh / bash / zsh

- Parse: `bash -n <file>`, or `sh -n <file>` when the shebang is POSIX `sh`.
- Static hints: `shellcheck <file>` when installed; `shfmt -d <file>` for format drift.
- Check: `set -euo pipefail` where the dialect supports it; every expansion
  quoted; `mktemp` for temp files with a `trap` cleanup; no `eval` of external
  data; no `curl | bash`; no unguarded `rm -rf` on a variable.
- A `sh` script using bash-only syntax (`[[`, arrays, `source`) is a portability
  finding.

## Python

- Parse: `python3 -m py_compile <file>` into a temp bytecode dir; do not import
  the module. `ruff check <file>` only when configured or installed.
- Check: input validated at the boundary, paths via `pathlib`, no `shell=True`
  on untrusted input, exceptions handled at the exit boundary, secrets read
  from the environment rather than written as literals.

## Node / TypeScript

- Parse: `node --check <file>` for JS. TypeScript needs the project compiler;
  report `skipped: no tsc` when it is unavailable.
- Check: promise rejections handled, `await` on async paths, no `eval`, no
  `child_process` interpolation of untrusted strings, env vars validated.

## Other interpreters

Profile from the shebang. With no declared interpreter and no known parser,
report `skipped: no parser` and continue with the language-neutral axes.
