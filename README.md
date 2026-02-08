# Autumn 🍂

Autumn is a safe file-sorting utility that organizes a folder into categorized subfolders based on file type.

## Why Autumn exists

Folders like Downloads often turn into a landfill of files: screenshots, installers, PDFs, videos, and code files all mixed together.

Autumn helps by sorting files into clear categories so you can review and delete what you don’t need — **without deleting anything automatically**.

## What Autumn does

- Scans a single folder (top-level only)
- Detects file types using file extensions
- Creates category folders if they do not exist
- Moves files into their respective category folders
- Prints a summary of what was moved

## What Autumn does NOT do

- ❌ Does NOT delete any files
- ❌ Does NOT inspect file contents (extension-based only)
- ❌ Does NOT recurse into subfolders
- ❌ Does NOT overwrite files intentionally

## Categories

Autumn currently sorts files into the following categories:

- PowerPoint (`.ppt`, `.pptx`)
- Excel (`.xls`, `.xlsx`)
- PDF (`.pdf`)
- Word (`.doc`, `.docx`)
- Images (`.jpg`, `.jpeg`, `.png`)
- Video (`.mp4`)
- Audio (`.mp3`)
- Executables (`.exe`)
- Code (`.py`, `.js`, `.java`, `.cpp`, `.c`, `.html`, `.css`)
- Others (anything not listed above)



## How to use Autumn safely

⚠️ **Always test on a sandbox folder first.**

1. Create a test folder (for example: `test_downloads`)
2. Copy some files into it
3. Run Autumn on that folder
4. Verify the results
5. Only then run it on real folders

## How to run

Make sure you have Python 3 installed.

```bash
python autumn.py


No flags. No complexity. Honest.

---

## Step 8 — Status / future improvements (optional but classy)

End with this:

```markdown
## Project status

Autumn is a personal utility project and is still evolving.

Planned improvements:
- Dry-run mode
- Filename collision handling
- Configurable categories