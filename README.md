# 📂 File Organizer & Unorganizer

A simple Python utility that automatically organizes files in a folder by file type and can also restore them back to their original location.

## ✨ Features

### File Organizer
- Automatically sorts files into categorized folders:
  - Images
  - Videos
  - Documents
  - Audio
  - Archives
  - Code
  - Others
- Prevents file overwriting by automatically renaming duplicates.
- Supports **Dry Run Mode** to preview changes before moving files.
- Works with both command-line arguments and interactive input.

### File Unorganizer
- Reverses the organization process.
- Moves files from category folders back into the parent folder.
- Removes empty category folders after restoration.
- Supports **Dry Run Mode** for safe previews.

---

## 📁 Supported Categories

| Category | File Types |
|-----------|------------|
| Images | .jpg, .jpeg, .png, .gif, .bmp, .svg, .webp, .tiff |
| Videos | .mp4, .mkv, .avi, .mov, .wmv, .flv, .webm |
| Documents | .pdf, .docx, .doc, .txt, .pptx, .ppt, .xlsx, .xls, .odt, .csv |
| Audio | .mp3, .wav, .aac, .flac, .ogg, .m4a, .wma |
| Archives | .zip, .rar, .7z, .tar, .gz, .bz2, .xz |
| Code | .py, .js, .ts, .html, .css, .java, .cpp, .c, .h, .rb, .go, .rs, .php, .sh, .bat, .ps1, .json, .yaml, .yml, .xml |
| Others | Any unsupported file type |

---

## 🚀 Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/file-organizer.git
cd file-organizer
```

Make sure Python 3.10+ is installed.

---

## 📦 Usage

### Organize Files

#### Interactive Mode

```bash
python file_organizer.py
```

You will be prompted to enter a folder path.

#### Command-Line Mode

```bash
python file_organizer.py /path/to/folder
```

#### Dry Run

Preview changes without moving files:

```bash
python file_organizer.py /path/to/folder --dry-run
```

---

### Unorganize Files

#### Interactive Mode

```bash
python file_unorganizer.py
```

#### Command-Line Mode

```bash
python file_unorganizer.py /path/to/folder
```

#### Dry Run

```bash
python file_unorganizer.py /path/to/folder --dry-run
```

---

## 📸 Example

### Before Organizing

```text
Downloads/
├── photo.jpg
├── report.pdf
├── song.mp3
├── script.py
└── archive.zip
```

### After Organizing

```text
Downloads/
├── Images/
│   └── photo.jpg
├── Documents/
│   └── report.pdf
├── Audio/
│   └── song.mp3
├── Code/
│   └── script.py
└── Archives/
    └── archive.zip
```

### After Unorganizing

```text
Downloads/
├── photo.jpg
├── report.pdf
├── song.mp3
├── script.py
└── archive.zip
```

---

## 🛡️ Duplicate File Protection

If a file with the same name already exists in the destination folder, the script automatically renames the new file:

```text
report.pdf
report (1).pdf
report (2).pdf
```

This ensures that no files are overwritten.

---

## 📋 Requirements

- Python 3.10+
- Standard Library Only

No external dependencies are required.

---

## 🏗 Project Structure

```text
project/
│
├── file_organizer.py
├── file_unorganizer.py
└── README.md
```

---

## 🤝 Contributing

Contributions, improvements, and suggestions are welcome.

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License.

---

## ⭐ Support

If you find this project useful, consider giving it a star on GitHub.
