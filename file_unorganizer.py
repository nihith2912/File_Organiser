"""
file_unorganizer.py — Reverses file_organizer.py by moving all files from
subfolders back into the parent folder, then removing the empty folders.

Usage:
    python file_unorganizer.py                        # prompts for folder path
    python file_unorganizer.py /path/to/folder        # uses given path
    python file_unorganizer.py /path/to/folder --dry-run  # preview only
"""

import os
import sys
import shutil
import argparse
from pathlib import Path

ORGANIZER_FOLDERS = {
    "Images", "Videos", "Documents", "Audio", "Archives", "Code", "Others"
}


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


def unorganize_folder(folder: Path, dry_run: bool = False) -> tuple[list, list]:
    """
    Move all files from immediate subfolders back into *folder*.
    Only touches subfolders that match the known organizer category names.
    Returns (moved_files, errors).
    """
    moved = []
    errors = []
    label = "[DRY RUN] " if dry_run else ""

    subfolders = [
        d for d in folder.iterdir()
        if d.is_dir() and d.name in ORGANIZER_FOLDERS
    ]

    if not subfolders:
        print("No organizer subfolders found (Images, Videos, Documents, etc.).")
        print("Nothing to reverse.")
        return moved, errors

    print(f"\nFound {len(subfolders)} category folder(s): {', '.join(d.name for d in subfolders)}\n")

    for subfolder in sorted(subfolders):
        files = [f for f in subfolder.iterdir() if f.is_file()]
        if not files:
            print(f"  [{subfolder.name}] — empty, skipping")
            continue

        for file in files:
            destination = resolve_destination(folder / file.name)
            try:
                if not dry_run:
                    shutil.move(str(file), str(destination))
                print(f"  {label}[{subfolder.name}] {file.name}  →  {destination.name}")
                moved.append(file.name)
            except Exception as exc:
                print(f"  ERROR moving {file.name}: {exc}")
                errors.append(file.name)

    # Remove now-empty category folders
    if not dry_run:
        print()
        for subfolder in subfolders:
            try:
                remaining = list(subfolder.iterdir())
                if not remaining:
                    subfolder.rmdir()
                    print(f"  Removed empty folder: {subfolder.name}/")
                else:
                    print(f"  Kept non-empty folder: {subfolder.name}/ ({len(remaining)} item(s) remain)")
            except Exception as exc:
                print(f"  Could not remove {subfolder.name}/: {exc}")

    return moved, errors


def print_summary(moved: list, errors: list) -> None:
    print("\n" + "=" * 50)
    print("SUMMARY")
    print("=" * 50)
    print(f"  Files moved back : {len(moved)}")
    if errors:
        print(f"  Errors           : {len(errors)}")
        for e in errors:
            print(f"    - {e}")
    print("=" * 50)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Undo file_organizer.py — move files back to parent folder.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    parser.add_argument(
        "folder",
        nargs="?",
        help="Path to the organized folder (will prompt if omitted)",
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
        raw = input("Enter the folder path to reverse: ").strip().strip('"').strip("'")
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

    moved, errors = unorganize_folder(folder, dry_run=args.dry_run)
    print_summary(moved, errors)


if __name__ == "__main__":
    main()
