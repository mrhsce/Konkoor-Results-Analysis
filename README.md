# Konkoor Results Analysis

This repository contains a small Python data-extraction and analysis project for
Iranian **Konkoor** results. It parses raw result pages, stores the extracted
records in a SQLite database, and generates a set of text-based summary reports
about acceptance rates, universities, courses, and age distributions.

The repository already includes a prebuilt database and generated reports, so you
can inspect the data immediately. The scripts are still useful if you want to
rebuild the database or regenerate the summaries from raw HTML files.

## What the project does

1. Reads raw HTML result pages from a source folder.
2. Extracts student/result fields from each page.
3. Saves the data to `dataset.db` in a single table named `studentResult`.
4. Runs aggregate SQL queries to create summary text files.

## Repository layout

| Path | Description |
| --- | --- |
| `extractor.py` | Parses raw HTML result pages and inserts rows into `dataset.db`. |
| `query.py` | Runs SQL analysis queries and writes summary `.txt` files. |
| `dataset.db` | Prebuilt SQLite database containing the extracted results. |
| `dataset - backup.db` | Backup copy of the database. |
| `Source/saghez/` | Raw source material for one dataset slice, including HTML pages and a text report export. |
| `report/` | Generated summary reports produced from the SQLite database. |
| `LICENSE` | MIT license. |

## Data model

The SQLite database contains one table:

`studentResult`

Columns:

- `kId` – record identifier from the source file name
- `name` – first name
- `family` – family/last name
- `gender` – gender flag (`1` = boy, `0` = girl)
- `birthYear` – birth year used for age calculations
- `result` – acceptance flag (`1` = accepted, `0` = not accepted)
- `course` – accepted course/major
- `courseId` – course identifier
- `university` – university name
- `nationalId` – national identifier from the source record
- `folderId` – folder/reference identifier
- `volCode` – volume/code value from the source page

## Generated reports

The analysis script produces the following text reports:

- `General.txt` – overall totals and acceptance percentages
- `universities.txt` – accepted results grouped by university
- `courses.txt` – accepted results grouped by course
- `boysCourses.txt` – accepted results grouped by course for boys
- `girlsCourses.txt` – accepted results grouped by course for girls
- `age.txt` – overall age distribution
- `boysAge.txt` – age distribution for boys
- `girlsAge.txt` – age distribution for girls

These files are already included under `report/` in this repository.

## Requirements

- Python 3.8 or newer
- `beautifulsoup4` for HTML parsing

SQLite support is provided by Python’s standard library (`sqlite3`), so no
separate database server is needed.

## Quick start

If you only want to inspect the existing data, you can open `dataset.db` with
any SQLite client or read the text files in `report/`.

To regenerate the project from source, follow the steps below.

### 1) Create and activate a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2) Install the Python dependency

```bash
pip install beautifulsoup4
```

### 3) Prepare the raw HTML source files

The raw pages used by the extractor live under `Source/saghez/html/` in this
repository. There is also a zipped copy at `Source/saghez-318525.zip`.

If you want to rebuild the database from a different folder, update the `path`
variable near the bottom of `extractor.py` so it points to your local HTML
directory.

> **Important:** `extractor.py` currently contains a hardcoded Windows path from
> the original development environment. You must change it before running the
> script on another machine.

### 4) Rebuild the SQLite database

Run the extractor from the repository root:

```bash
python extractor.py
```

This creates or updates `dataset.db` and inserts one row per HTML file.

### 5) Generate the summary reports

```bash
python query.py
```

This reads `dataset.db` and writes the report text files to the current working
directory. The committed `report/` folder contains copies of the expected output.

## Working with the database directly

You can inspect the database from the command line, a GUI client, or a short
Python snippet. For example:

```bash
python3 - <<'PY'
import sqlite3

conn = sqlite3.connect('dataset.db')
cur = conn.cursor()

print(cur.execute('SELECT count(*) FROM studentResult').fetchone()[0])
print(cur.execute('SELECT count(*) FROM studentResult WHERE result = 1').fetchone()[0])
PY
```

## Notes and limitations

- The project was written for a specific result-page structure, so it expects the
  HTML tables to look like the included samples.
- The scripts are intentionally simple and use direct SQL queries rather than a
  larger framework.
- `query.py` writes its outputs into the current directory. If you want the
  files to stay under `report/`, move or copy them there after running the
  script, or adjust the output paths in the script.
- `dataset - backup.db` is a preserved copy of the database and can be used as a
  fallback if you want to compare versions.

## Example results from the included database

The prebuilt `dataset.db` currently contains:

- 594 total records
- 221 accepted records
- 373 not-accepted records

## License

This project is released under the MIT License. See `LICENSE` for details.
