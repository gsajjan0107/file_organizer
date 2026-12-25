# File Organizer Automation

A Python automation tool that organizes files in a directory into categorized folders based on their file extensions.

## Features

- Scans a user-specified directory.
- Automatically identifies file types using their extensions.
- Creates category folders when needed.
- Moves files into their respective folders.
- Handles duplicate filenames by generating numbered alternatives.
- Supports repeated execution without overwriting existing files.

## Supported File Types

| Category | Extensions |
|---|---|
| Images | `.jpg`, `.jpeg`, `.png`, `.gif` |
| Documents | `.pdf`, `.docx`, `.txt` |
| Spreadsheets | `.xlsx`, `.csv` |
| Videos | `.mp4`, `.mkv`, `.mov` |
| Audios | `.mp3`, `.wav` |
| Archives | `.zip`, `.rar` |
| Others | All unsupported extensions |

## Project Structure

```text
File-Organizer/
│
├── main.py
└── README.md
```

## Requirements

- Python 3.8 or later
- No external dependencies

## How to Run

1. Clone this repository:

   ```bash
   git clone https://github.com/gsajjan0107/file_organizer.git
   ```

2. Navigate to the project directory:

   ```bash
   cd File-Organizer
   ```

3. Run the program:

   ```bash
   python main.py
   ```

4. Enter the directory path you want to organize when prompted.

## Example

**Before:**

```text
Downloads/
├── photo.jpg
├── report.pdf
├── data.csv
├── song.mp3
└── movie.mp4
```

**After:**

```text
Downloads/
├── Images/
│   └── photo.jpg
├── Documents/
│   └── report.pdf
├── Spreadsheets/
│   └── data.csv
├── Audios/
│   └── song.mp3
└── Videos/
    └── movie.mp4
```

## Technologies Used

- Python
- pathlib
- shutil

## Concepts Practiced

- File and directory handling
- Working with file extensions
- Conditional statements
- Loops and sets
- Functions and return values
- File movement and path manipulation
- Handling duplicate filenames

## Future Improvements

- Add a dry-run mode to preview file movements.
- Implement logging.
- Improve exception handling.
- Add automated tests.
- Support recursive directory organization.

## Author

Girish Sajjan
