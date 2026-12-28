# NotepadX

A small desktop text editor written in Python with PySide6 (the official Python library for the Qt GUI toolkit).

## Screenshots

![Editing a text file](screenshots/editor.png)

![File menu](screenshots/file-menu.png)

![Edit menu](screenshots/edit-menu.png)

![Unsaved changes prompt](screenshots/save-prompt.png)

## Run it

```bash
pip install -r requirements.txt
python app.py
```

## Test it

```bash
python -m unittest -v test_app
```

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
| Clear | none | Empties the editor. Can be undone |
| Cut / Copy / Paste | Ctrl+X / C / V | Clipboard actions |
| Select All | Ctrl+A | Selects all text |
| Wrap Text | Ctrl+Shift+W | Turns line wrapping on and off |

Shortcuts shown are the Windows defaults.

### Window

- Fixed-width (monospace) font, 12 pt.
- The title bar shows the current file name.
- The status bar shows a short tip when you hover over a menu item.
- Errors when opening or saving appear in a message box.
- Asks to save unsaved changes before you close the app or open another file.

### Files

- Files are read and saved as UTF-8. A file in another encoding may show an error instead of opening.
- Saving keeps the file's line endings. A file with mixed endings gets the system default.
- A failed save leaves the old file untouched.

## Project layout

```
app.py              the whole application
icons/              menu and window icons
test_app.py         tests
requirements.txt    dependencies
```
