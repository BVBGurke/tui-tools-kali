# Hacking Toolbox

A rebuilt, modular terminal application with a desktop-style interaction model:

- expandable navigation tree
- one fluid, scrollable content surface
- dynamic ASCII section headers
- live operations rendered inline instead of in a right-side execution panel
- real JSON settings editable from inside the application
- managed workspace folders under `tool-data/`

## Run

```bash
python main.py
```

Useful helper commands:

```bash
python main.py --report
python main.py --paths
python main.py --settings
python main.py --workspace
```

## Requirements

- Python 3.10+
- `curses` support for the interactive UI

Notes:

- Linux and macOS usually include `curses`.
- On Windows, run inside WSL/Linux or install `windows-curses`.
- Even without curses, the launcher still prepares `settings.json` and `tool-data/`.

## Interface Model

- The old right-side execution panel is gone.
- The application now uses one main content surface that scrolls naturally.
- The left side contains an expandable menu tree with feature groups and submenus.
- Every section draws its own ASCII header and subtitle dynamically.

## Main Feature Groups

- `Dashboard`
- `Workspace`
- `Operations`
- `Settings`
- `Help`

## Settings

The application persists settings in [settings.json](C:/Users/gerdi/Jannis/Hacken/tui-tools/settings.json).

Editable settings include:

- theme
- layout
- density
- menu width
- refresh interval
- footer hints
- remembered session behavior
- start section
- ASCII header style

## Project Structure

```text
tui-tools/
|- main.py
|- settings.json
|- tool-data/
|- toolbox/
|  |- app.py
|  |- bootstrap.py
|  |- configuration.py
|  |- keys.py
|  |- runtime.py
|  |- content/
|  |- models/
|  |- services/
|  |- sections/
|  `- ui/
`- README.md
```

## Managed Workspace

The application creates and maintains these workspace areas automatically:

- `exploits/linux`, `exploits/windows`, `exploits/web`, `exploits/local`, `exploits/research`, `exploits/drafts`
- `payloads/shells`, `payloads/web`, `payloads/staged`, `payloads/custom`, `payloads/templates`
- `scans/quick`, `scans/full`, `scans/notes`, `scans/history`, `scans/exports`
- `wordlists/users`, `wordlists/passwords`, `wordlists/custom`, `wordlists/merged`
- `loot/creds`, `loot/hashes`, `loot/files`, `loot/reports`
- `notes/targets`, `notes/findings`, `notes/ideas`, `notes/retros`
- `scripts/recon`, `scripts/privesc`, `scripts/helpers`, `scripts/automation`
