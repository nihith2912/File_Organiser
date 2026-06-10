"""
file_organizer.py — Automatically organizes files in a folder by type.

Usage:
    python file_organizer.py                        # prompts for folder path
    python file_organizer.py /path/to/folder        # uses given path
    python file_organizer.py /path/to/folder --dry-run  # preview without moving
"""

import os
import sys
import shutil
import argparse
from pathlib import Path

CATEGORIES = {
    "Images":    {".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp", ".tiff"},
    "Videos":    {".mp4", ".mkv", ".avi", ".mov", ".wmv", ".flv", ".webm"},
    "Documents": {".pdf", ".docx", ".doc", ".txt", ".pptx", ".ppt", ".xlsx", ".xls", ".odt", ".csv"},
    "Audio":     {".mp3", ".wav", ".aac", ".flac", ".ogg", ".m4a", ".wma"},
    "Archives":  {".zip", ".rar", ".7z", ".tar", ".gz", ".bz2", ".xz"},
    "Code":      {".py", ".js", ".ts", ".html", ".css", ".java", ".cpp", ".c", ".h",
                  ".rb", ".go", ".rs", ".php", ".sh", ".bat", ".ps1", ".json", ".yaml", ".yml", ".xml"},
    "Others":    set(),
}


def get_category(extension: str) -> str:
    ext = extension.lower()
    for category, extensions in CATEGORIES.items():
        if ext in extensions:
            return category
    return "Others"


def resolve_destination(dest_path: Path) -> Path:
    """Return a unique path if dest_path already exists (avoids overwriting)."""
    if not dest_path.exists():
        return dest_path
    stem = dest_path.stem
    suffix = dest_path.suffix
    parent = dest_path.parent
    counter = 1
    while True:
        new_path = parent / f"{stem} ({counter}){suffix}"
        if not new_path.exists():
            return new_path
        counter += 1


def organize_folder(folder: Path, dry_run: bool = False) -> dict:
    """
    Scan *folder* and move each file into a category subfolder.
    Returns a summary dict: { category: [list of moved files] }.
    """
    summary: dict[str, list[str]] = {cat: [] for cat in CATEGORIES}
    errors: list[str] = []

    files = [f for f in folder.iterdir() if f.is_file()]

    if not files:
        print("No files found in the folder.")
        return summary

    print(f"\nScanning {len(files)} file(s) in: {folder}\n")

    for file in files:
        category = get_category(file.suffix)
        target_dir = folder / category

        if not dry_run:
            target_dir.mkdir(exist_ok=True)

        destination = resolve_destination(target_dir / file.name)
        label = "[DRY RUN] " if dry_run else ""

        try:
            if not dry_run:
                shutil.move(str(file), str(destination))
            print(f"  {label}[{category}] {file.name}  →  {destination.relative_to(folder)}")
            summary[category].append(file.name)
        except Exception as exc:
            print(f"  ERROR moving {file.name}: {exc}")
            errors.append(file.name)

    return summary, errors


def print_summary(summary: dict, errors: list) -> None:
    print("\n" + "=" * 50)
    print("SUMMARY")
    print("=" * 50)
    total = 0
    for category, files in summary.items():
        if files:
            print(f"  {category:12s}: {len(files)} file(s)")
            total += len(files)
    print(f"\n  Total moved : {total}")
    if errors:
        print(f"  Errors      : {len(errors)}")
    print("=" * 50)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Organize files in a folder by type.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    parser.add_argument(
        "folder",
        nargs="?",
        help="Path to the folder to organize (will prompt if omitted)",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview what would happen without moving any files",
    )
    return parser.parse_args()


def get_folder_path(cli_path: str | None) -> Path:
    if cli_path:
        folder = Path(cli_path)
    else:
        raw = input("Enter the folder path to organize: ").strip().strip('"').strip("'")
        folder = Path(raw)

    if not folder.exists():
        print(f"Error: path does not exist — {folder}")
        sys.exit(1)
    if not folder.is_dir():
        print(f"Error: path is not a folder — {folder}")
        sys.exit(1)

    return folder.resolve()


def main() -> None:
    args = parse_args()
    folder = get_folder_path(args.folder)

    if args.dry_run:
        print("\n[DRY RUN MODE — no files will be moved]")

    summary, errors = organize_folder(folder, dry_run=args.dry_run)
    print_summary(summary, errors)


if __name__ == "__main__":
    main()
