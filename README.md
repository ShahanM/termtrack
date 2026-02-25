# TermTrack: Modular Terminal Session Monitor

**TermTrack** is a lightweight, `htop`-inspired TUI (Text User Interface) designed to give a birds-eye view of your active terminal sessions.

Built with **Python**, **Textual**, and **psutil**, it is designed to be independent of any specific Desktop Environment (DE) while allowing for powerful, modular integration through a plugin system. In hindsight the plugin system was simply, hubris, and thus is left unfinished.

## Installation

1. **Clone the repository:**

```bash
git clone https://github.com/ishahanm/termtrack.git
cd termtrack

```

**Install dependencies:**

```bash
pip install textual psutil

```

## Usage

Run the monitor directly from your terminal:

```bash
python main.py

```

### Keybindings

| Key | Action |
| --- | --- |
| `f` | Toggle VS Code session filter |
| `q` | Quit TermTrack |
| `Arrows` | Navigate the session list |

---

## Plugin

TermTrack is designed to be DE-agnostic. By default, it uses standard `procfs` data. However, if you want to pull window titles or use "jump-to-window" features on a specific DE (like **COSMIC** or **GNOME**), you can drop a plugin into the `plugins/` directory.

### How to add a plugin

1. Create a file in `plugins/` named after your `$XDG_CURRENT_DESKTOP` (e.g., `cosmic.py`).
2. Implement a `Plugin` class:

```python
class Plugin:
    def get_window_title(self, pid: int) -> str:
        """Logic to fetch window title for a specific PID on your DE."""
        return "My Window Title"

    def jump_to_window(self, pid: int) -> bool:
        """Logic to focus the window belonging to this PID."""
        return True

```

The core engine will automatically detect your DE and attempt to load the matching plugin.

## Development & Philosophy

This project was born out of a need for a very specific personal use case where, like browser tabs, I often have many terminals sessions open across different workspaces and VS Code windows. I needed a quick way to what was running and where without having to go on an adventure through my workspaces or multiple VS Code windows.

## License

MIT
