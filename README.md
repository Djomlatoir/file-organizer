# 📂 File Organizer

Python skripta koja automatski organizuje fajlove u zadatom folderu prema njihovoj ekstenziji. Za svaku kategoriju kreira poseban podfolder i premešta fajlove u njega.

## Podržane kategorije

| Kategorija     | Ekstenzije                                                                                   |
|----------------|----------------------------------------------------------------------------------------------|
| **Images**     | `.jpg` `.jpeg` `.png` `.gif` `.bmp` `.svg` `.webp` `.ico` `.tiff` `.tif`                     |
| **Documents**  | `.pdf` `.doc` `.docx` `.xls` `.xlsx` `.ppt` `.pptx` `.txt` `.csv` `.odt` `.rtf` `.md`       |
| **Audio**      | `.mp3` `.wav` `.flac` `.aac` `.ogg` `.wma` `.m4a`                                            |
| **Video**      | `.mp4` `.avi` `.mkv` `.mov` `.wmv` `.flv` `.webm`                                            |
| **Archives**   | `.zip` `.rar` `.tar` `.gz` `.7z` `.bz2` `.xz`                                                |
| **Code**       | `.py` `.js` `.jsx` `.ts` `.tsx` `.html` `.css` `.scss` `.java` `.cpp` `.c` `.h` `.hpp`      |
|                | `.json` `.xml` `.yaml` `.yml` `.sql` `.sh` `.bat` `.ps1`                                      |
| **Executables**| `.exe` `.msi` `.apk` `.dmg` `.deb` `.rpm`                                                    |
| **Other**      | Sve ostale ekstenzije / fajlovi bez ekstenzije                                               |

## Kako koristiti

### 1. Pokretanje (bilo koji od načina)

```bash
# Interaktivno – skripta će tražiti putanju
python organize_files.py

# Direktno sa CLI argumentom
python organize_files.py C:\Users\Ime\Downloads
python organize_files.py /home/korisnik/Downloads
```

### 2. Unesite putanju do foldera koji želite da sredite

```
Unesite putanju do foldera: C:\Users\Ime\Desktop\haos
```

### 3. Skripta će:

-   Kreirati podfoldere (`Images/`, `Documents/`, `Audio/`, …) ako već ne postoje.
-   Premestiti svaki fajl u odgovarajući podfolder.
-   Ako fajl sa istim imenom već postoji na odredištu, automatski će dodati brojčani sufiks (npr. `fajl_1.pdf`).

## Primer

**Pre pokretanja:**

```
Downloads/
├── 🖼️ slika.jpg
├── 📄 izvestaj.pdf
├── 🎵 pesma.mp3
├── script.py
└── app.exe
```

**Posle pokretanja:**

```
Downloads/
├── Images/
│   └── 🖼️ slika.jpg
├── Documents/
│   └── 📄 izvestaj.pdf
├── Audio/
│   └── 🎵 pesma.mp3
├── Code/
│   └── script.py
├── Executables/
│   └── app.exe
```

## Napomene

-   Skripta **ne ulazi u postojeće podfoldere** — organizuje samo fajlove na prvom nivou.
-   Skriveni fajlovi (oni koji počinju sa `.` na Unix sistemima) se preskaču.
-   Ukoliko fajl nema ekstenziju ili ekstenzija nije prepoznata, biće premešten u folder `Other/`.
