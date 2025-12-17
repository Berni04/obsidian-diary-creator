# Obsidian Diary Creator

A simple Python script that generates daily diary `.md` files for Obsidian with automatic index linking.

## Features

- Creates daily `.md` files for any month (format: `2025-12-01.md`)
- Automatically creates/updates index files:
  - `Diary.md` → links to years
  - `2025.md` → links to months
  - `12 December.md` → links to all days
- Skips existing files (won't overwrite your notes)
- Smart updates (only adds missing day links)

## Folder Structure

```
\00 Diary\
├── Diary.md              → [[2025]]
├── 2025.md               → [[12 December]]
└── 2025\
    ├── 12 December.md    → [[2025-12-01]], [[2025-12-02]], ...
    └── 12 December\
        ├── 2025-12-01.md
        ├── 2025-12-02.md
        └── ...
```

## Usage

```bash
python diary_creator.py
```

The script will prompt you for:
1. Base diary directory path (e.g., `C:\Obsidian\00 Diary`)
2. Year (e.g., `2025`)
3. Month (1-12)

## Requirements

- Python 3.6+
- No external dependencies
