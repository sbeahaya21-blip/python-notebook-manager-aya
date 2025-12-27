# Personal Notebook Manager

A simple Python console application for managing personal notes.  
Each note has a **title**, **content**, **tags**, and a **creation date**, and all notes are saved in a JSON file so they are kept between sessions.

## Features

- Add a new note
- List all notes
- Search notes by keyword (in title or content)
- Filter notes by tag
- Edit an existing note
- Delete a note
- Save notes to a JSON file
- Load notes automatically on startup
- Automatic date for each new note (YYYY-MM-DD)

## Technologies

- Built-in modules: `json`

## Project Structure

```text
python-notebook-manager-<your-name>/
│
├── notebook_manager.py   # Main Python program
└── notes.json            # Data file (created automatically after first run)
