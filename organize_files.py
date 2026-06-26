#!/usr/bin/env python3
"""
organize_files.py — Organizuje fajlove u zadatom folderu po tipu ekstenzije.

Svaka kategorija dobija svoj podfolder (PDFs, Images, Documents, itd.),
a fajlovi se automatski premeštaju u odgovarajući folder.
"""

import os
import shutil
import sys
from pathlib import Path

# ---------------------------------------------------------------------------
# Mapa ekstenzija → naziv foldera (kategorije)
# ---------------------------------------------------------------------------
EXTENSION_MAP: dict[str, str] = {
    # Slike
    ".jpg":  "Images",
    ".jpeg": "Images",
    ".png":  "Images",
    ".gif":  "Images",
    ".bmp":  "Images",
    ".svg":  "Images",
    ".webp": "Images",
    ".ico":  "Images",
    ".tiff": "Images",
    ".tif":  "Images",

    # Dokumenti
    ".pdf":   "Documents",
    ".doc":   "Documents",
    ".docx":  "Documents",
    ".xls":   "Documents",
    ".xlsx":  "Documents",
    ".ppt":   "Documents",
    ".pptx":  "Documents",
    ".txt":   "Documents",
    ".csv":   "Documents",
    ".odt":   "Documents",
    ".rtf":   "Documents",
    ".md":    "Documents",

    # Audio
    ".mp3":  "Audio",
    ".wav":  "Audio",
    ".flac": "Audio",
    ".aac":  "Audio",
    ".ogg":  "Audio",
    ".wma":  "Audio",
    ".m4a":  "Audio",

    # Video
    ".mp4":  "Video",
    ".avi":  "Video",
    ".mkv":  "Video",
    ".mov":  "Video",
    ".wmv":  "Video",
    ".flv":  "Video",
    ".webm": "Video",

    # Arhive
    ".zip":  "Archives",
    ".rar":  "Archives",
    ".tar":  "Archives",
    ".gz":   "Archives",
    ".7z":   "Archives",
    ".bz2":  "Archives",
    ".xz":   "Archives",

    # Izvorni kod
    ".py":   "Code",
    ".js":   "Code",
    ".jsx":  "Code",
    ".ts":   "Code",
    ".tsx":  "Code",
    ".html": "Code",
    ".css":  "Code",
    ".scss": "Code",
    ".java": "Code",
    ".cpp":  "Code",
    ".c":    "Code",
    ".h":    "Code",
    ".hpp":  "Code",
    ".json": "Code",
    ".xml":  "Code",
    ".yaml": "Code",
    ".yml":  "Code",
    ".sql":  "Code",
    ".sh":   "Code",
    ".bat":  "Code",
    ".ps1":  "Code",

    # Izvršni fajlovi
    ".exe":  "Executables",
    ".msi":  "Executables",
    ".apk":  "Executables",
    ".dmg":  "Executables",
    ".deb":  "Executables",
    ".rpm":  "Executables",
}

# Fabrika za "Other" kategoriju – fajlovi koji nemaju poznatu ekstenziju
FOLDER_OTHER = "Other"


# ---------------------------------------------------------------------------
# Pomoćne funkcije
# ---------------------------------------------------------------------------
def folder_name_for(ext: str) -> str:
    """Vraća naziv kategorije na osnovu ekstenzije (malim slovima)."""
    return EXTENSION_MAP.get(ext.lower(), FOLDER_OTHER)


def organize_folder(target: str) -> None:
    """
    Organizuje fajlove u *target* folderu:
      1. Čita listu fajlova (ne dira podfoldere).
      2. Kreira podfoldere prema kategorijama ako ne postoje.
      3. Premesta fajlove u odgovarajući podfolder.
    """
    target_path = Path(target).resolve()

    if not target_path.is_dir():
        print(f"❌ Greška: '{target}' nije validan folder ili ne postoji.")
        sys.exit(1)

    # Prikupi samo fajlove (preskačemo podfoldere)
    items = [p for p in target_path.iterdir() if p.is_file()]

    if not items:
        print("ℹ️  Folder je prazan — nema fajlova za organizovanje.")
        return

    moved_count = 0

    for file_path in items:
        # Preskoči skrivene fajlove (Unix stil) i fajlove koji počinju sa tačkom
        if file_path.name.startswith("."):
            print(f"⏭️  Preskačem skriveni fajl: {file_path.name}")
            continue

        ext = file_path.suffix  # npr. ".pdf", "" (ako nema ekstenzije)
        folder = folder_name_for(ext)
        dest_dir = target_path / folder
        dest_dir.mkdir(exist_ok=True)

        dest_path = dest_dir / file_path.name

        # Ako fajl već postoji na odredištu, dodaj brojčani sufiks
        if dest_path.exists():
            stem = file_path.stem
            counter = 1
            while True:
                new_name = f"{stem}_{counter}{ext}"
                dest_path = dest_dir / new_name
                if not dest_path.exists():
                    break
                counter += 1

        shutil.move(str(file_path), str(dest_path))
        print(f"✅ {file_path.name} → {folder}/")
        moved_count += 1

    print(f"\n🎉 Organizovano {moved_count} fajl(ova) u folderu: {target_path}")


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------
def main() -> None:
    print("=" * 50)
    print("  📂 File Organizer — sortiranje fajlova po ekstenziji")
    print("=" * 50)

    # Pitanje za putanju – ako je prosleđen CLI argument, koristi njega
    if len(sys.argv) > 1:
        folder = " ".join(sys.argv[1:])
    else:
        folder = input("\nUnesite putanju do foldera: ").strip()

    if not folder:
        print("❌ Putanja ne može biti prazna.")
        sys.exit(1)

    organize_folder(folder)


if __name__ == "__main__":
    main()
