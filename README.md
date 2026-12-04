# Python_Migration

Beginner Python exercises for **data migration QA**: checking that product data in an old system is complete and correct before comparing it with a new one.

## What's inside

| File | Topic | Needs an Excel file |
|---|---|---|
| `basics/01_lists.py` | Lists | No |
| `basics/02_dicts.py` | Dictionaries | No |
| `basics/03_if.py` | `if` / `elif` / `else`, PASS and FAIL checks | No |
| `basics/04_for.py` | `for` loops, a small old-vs-new stock comparison | No |
| `basics/05_read_excel.py` | Loading Excel with pandas, filtering, barcode checks | Yes |
| `basics/06_test_qty.py` | PASS/FAIL tests for a "quantity above 0" filter | Yes |
| `basics/07_strings.py` | Cleaning and comparing text | No |
| `basics/08_functions.py` | Functions, `return`, default values | No |
| `basics/09_sets.py` | Sets, finding missing and repeated values | No |
| `basics/10_errors.py` | `try` / `except` for bad values | No |
| `basics/11_csv_files.py` | Writing and reading CSV files | No |
| `basics/12_fstrings.py` | f-strings, number formats, lined-up columns | No |
| `basics/13_while.py` | `while` loops, `break`, `continue`, limited retries | No |
| `basics/14_comprehensions.py` | List, dict and set comprehensions, `any` and `all` | No |
| `basics/15_sorting.py` | `sorted` with `key=`, `min`, `max`, `Counter` | No |
| `basics/16_json.py` | JSON text and files, nested data, missing keys | No |
| `basics/17_dates.py` | Reading, comparing and checking dates | No |
| `basics/18_compare_report.py` | A full old-vs-new comparison with a PASS/FAIL report | No |
| `basics/19_tuples.py` | Tuples, unpacking, `zip`, `enumerate` | No |
| `basics/20_regex.py` | Checking and cleaning text with patterns | No |
| `basics/21_files.py` | Text files and folders with `pathlib` | No |
| `basics/22_classes.py` | Classes with `@dataclass`, methods | No |
| `basics/23_testing.py` | Writing tests with `unittest` | No |
| `basics/24_pandas_compare.py` | Comparing two tables with `merge` and `groupby` | No |
| `basics/practice.py` | Tasks to solve yourself | No |

## Setup

You need Python 3.11 or newer. In PowerShell, from the project folder:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Run

```powershell
python basics\01_lists.py
```

## Data file for scripts 05 and 06

No data is included in this repository. To run these two scripts, put your own Excel export in the project folder and either name it `Copy of Products Nov 13.xlsx` or change the `FILE` line in each script.

The first sheet needs these column headers (extra spaces around a header are removed by the scripts):

| Column | Used by |
|---|---|
| `Barcode` | 05 |
| `Title` | 05 |
| `Price` | 05 |
| `On Hand Qty` | 05, 06 |

## What the quantity tests check

`06_test_qty.py` verifies that:

1. Every quantity is a number.
2. Every row kept by the filter is above 0.
3. No row left out by the filter is above 0.
4. Kept rows plus left-out rows equal the total.

To confirm the test can fail, change `qty > 0` to `qty >= 0` in the filter line. If your data has rows with quantity 0, you should see `FAIL`.

These checks cover the filter on the source file only. They do not prove that the data reached the new system.

## Data safety

Do not commit real exports, customer data, passwords or API tokens. `.gitignore` excludes common spreadsheet and secret files, but always check `git status` before committing.
