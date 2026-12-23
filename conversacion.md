<template>
## Objective
- Practice OpenCode in a small Python project: user asked conceptual questions (model variants, Plan vs Build agents), created a Python tutorial, a `notas.csv`, a `medias.py` grade-averages script, moved them into `src/`, and asked about a changed grade and the Windows equivalent of `~/.bashrc`.
- No outstanding task: the last exchange was the user declining ("no") to have `$PROFILE` created/configured.

## Requirements
- User prefers Spanish responses.
- `medias.py` requirements: read `notas.csv`, show per-student average and per-module average, 2 decimals with comma decimal separator, students sorted by average descending (ties alphabetical), invalid rows omitted with a warning, include course average, add `--suspensos` option to show only students with any grade below 5.
- Files live in `src/` (`src/medias.py`, `src/notas.csv`).

## Decisions
- `medias.py` uses `csv.DictReader` with `utf-8-sig`, detects module columns dynamically from header (first column `Alumno`), accepts `.` or `,` decimals, validates notes 0–10.
- `ARCHIVO_NOTAS = Path(__file__).with_name("notas.csv")` so moving both files to `src/` required no code changes.
- CLI via `argparse`: `--suspensos` flag and `--umbral NOTA` (default 5.0, validated 0–10).
- When filtering, module/course averages are computed only over shown students; header says "Alumnos con alguna nota por debajo de X" and lists failing subjects in parentheses.
- User edited `src/notas.csv` directly: Sofía Navarro's Programación grade changed 9.5 → 3.5.

## Work State
### Completed
- Answered model variant question: model `opencode/deepseek-v4.1-flash-free` variants `low`/`high`/`max`; session was on `high` (later switched to Build per user request).
- Explained Plan vs Build agents and how to switch (`Shift+Tab` or `Ctrl+X` then `a`).
- Created `TUTORIAL_PYTHON.md` (note: it no longer appeared in later directory listings; may have been removed externally).
- Created `notas.csv` with 8 invented students after verifying it did not exist.
- Planned then implemented `medias.py` per agreed spec, moved both into `src/`, verified outputs.
- Added and tested `--suspensos` / `--umbral`.
- Explained the changed grade (Sofía Navarro, Programación 9.5→3.5) and impact: Sofía avg 8.67→6.67, Programación avg 6.81→6.06, course avg 6.96→6.71; rankings and `--suspensos` set changed (now includes Sofía).
- Answered that `~/.bashrc` does not exist (`C:\Users\juanc\.bashrc`), and explained Windows equivalents (`$PROFILE` = `C:\Users\juanc\Documents\WindowsPowerShell\Microsoft.PowerShell_profile.ps1`, currently nonexistent).
- Offered to create/configure `$PROFILE`; user answered "no".

### Active
- (none)

### Blocked
- (none)

## Next Move
1. Wait for the user's next request; no pending action.

## Relevant Files
- `src/medias.py`: grade-averages CLI script with functions `cargar_datos`, `convertir_nota`, `media_alumno`, `medias_por_modulo`, `media_curso`, `alumnos_con_nota_baja`, `mostrar_resultado`, `analizar_argumentos`, `main`.
- `src/notas.csv`: 8 students with grades in Programación, Bases de datos, Entornos de desarrollo; Sofía Navarro has Programación 3.5.
- `opencode.json`: project config with `permission.edit`/`bash` set to `ask`.

## Important Context
- Repo git history: commits `c5966fe inicial`, `5e0f530 /undo`; staged rename of `medias.py`/`notas.csv` into `src/` and the Sofía grade edit appear as uncommitted/staged changes in `git status` (RM `notas.csv -> src/notas.csv`).
- Current `src/notas.csv` values: Lucía Fernández 8.5/7.0/9.0; Marcos Ruiz 6.0/5.5/7.5; Sofía Navarro 3.5/8.0/8.5; Javier Molina 4.5/6.5/5.0; Elena Castro 7.0/9.0/8.0; Diego Ortega 5.5/4.0/6.5; Nuria Delgado 10.0/9.5/9.0; Pablo Herrera 3.5/5.0/4.5.
- Current script output with edited CSV: course avg 6,71; Programación 6,06; Bases de datos 6,81; Entornos de desarrollo 7,25; `--suspensos` shows Sofía 6,67, Diego 5,33, Javier 5,33, Pablo 4,33.
- System shell is Windows PowerShell 5.1; tool output capture shows mojibake for accented chars, but files are UTF-8 and script itself works.
- User declined changes to `$PROFILE`.
</template>