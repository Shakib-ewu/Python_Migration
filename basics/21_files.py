# FILES and FOLDERS with pathlib

from pathlib import Path
from tempfile import TemporaryDirectory

# A temporary folder is deleted automatically, so your project stays clean
with TemporaryDirectory() as temp:
    folder = Path(temp)

    # 1. / joins a folder and a file name
    log = folder / "qa_log.txt"
    print("Exists before:", log.exists())

    # 2. Write a file. This replaces anything already in it
    log.write_text("TS-001 PASS\nTS-002 FAIL\n", encoding="utf-8")
    print("Exists after:", log.exists())

    # 3. "a" = append: add to the end and keep what is there
    with open(log, "a", encoding="utf-8") as f:
        f.write("TS-003 PASS\n")

    # 4. Read all lines into a list
    lines = log.read_text(encoding="utf-8").splitlines()
    print(lines)

    # 5. Keep only the failures
    failures = [line for line in lines if line.endswith("FAIL")]
    print("Failures:", failures)

    # 6. Parts of a file name
    print(log.name, "|", log.stem, "|", log.suffix)

    # 7. Make a sub-folder. exist_ok=True means no error if it is already there
    reports = folder / "reports"
    reports.mkdir(exist_ok=True)
    (reports / "day1.txt").write_text("ok", encoding="utf-8")
    (reports / "day2.txt").write_text("ok", encoding="utf-8")

    # 8. glob finds files by pattern. * means "anything"
    for file in sorted(reports.glob("*.txt")):
        print("Found:", file.name)

# 9. Reading a file that is not there raises FileNotFoundError
try:
    Path("no_such_file.txt").read_text(encoding="utf-8")
except FileNotFoundError:
    print("File not found")
