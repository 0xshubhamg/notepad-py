# NotepadX

A small desktop text editor written in Python with PySide6 (the official Python library for the Qt GUI toolkit).

## Run it

```bash
pip install PySide6
python app.py
```

Run it from the project folder. The icons are loaded from `./icons/`, relative to where you start the app.

## Features

### File menu

| Action | Shortcut | What it does |
|---|---|---|
| Open File | Ctrl+O | Opens a `.txt`, `.py` or `.md` file in the editor |
| Save File | Ctrl+S | Saves to the current file. Asks for a name if the file is new |
| Save As | Ctrl+Shift+S | Saves to a new file and switches to it |
| Print File | Ctrl+P | Opens the system print dialog and prints the text |

### Edit menu

| Action | Shortcut | What it does |
|---|---|---|
| Undo | Ctrl+Z | Reverts the last edit |
| Redo | Ctrl+Y | Applies it again |
| Clear | none | Empties the editor |
| Cut / Copy / Paste | Ctrl+X / C / V | Clipboard actions |
| Select All | Ctrl+A | Selects all text |
| Wrap Text | Ctrl+Shift+W | Meant to turn line wrapping on and off |

Shortcuts shown are the Windows defaults.

### Window

- Fixed-width (monospace) font, 12 pt.
- The title bar shows the current file name.
- The status bar shows a short tip when you hover over a menu item.
- Errors when opening or saving appear in a message box.

## Known problems

These are present in the current `app.py`. See [FIXES.md](FIXES.md) for the fixes.

- A failed save can leave the file empty.
- Closing the app or opening another file drops unsaved changes without asking.
- Wrap Text raises an error and does nothing.
- UTF-8 files show garbled characters on Windows.
- Clear cannot be undone.

## Project layout

```
app.py    the whole application
icons/    menu and window icons
docs/     this documentation
```
