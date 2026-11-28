"""
A quick check that every sample of the course still works.

    python tests/smoke_test.py

The samples are copied to a temporary folder and run there, so nothing in the
repository is changed. For every web application the test requests all the
addresses that need no parameters and expects an answer without an error.

The archives of the folder downloads must hold the current files of the samples
(tools/make_zips.py makes them). The solutions of the assignments (the folder
exercises) are checked as well:
the programs run with the answers a user would type, the SQL scripts run on a
course database, and the applications are requested like the samples.

Run it after changing the samples, or after upgrading the packages in requirements.txt.
"""

import os
import shutil
import sqlite3
import subprocess
import sys
import tempfile
from contextlib import closing
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# executed inside the folder of an application: requests the home address and every other
# GET address without parameters (the addresses are taken from the description of the application)
CHECK_APPLICATION = """
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)
paths = ["/"]
for path, operations in app.openapi()["paths"].items():
    if "get" in operations and "{" not in path and path != "/":
        paths.append(path)

failures = []
for path in paths:
    status = client.get(path).status_code
    # 422 only means that the address needs parameters; everything from 400 up is otherwise a failure
    if status >= 400 and status != 422:
        failures.append(f"{path} -> {status}")
if failures:
    raise SystemExit("; ".join(failures))
print(f"{len(paths)} addresses")
"""


def run(folder: Path, arguments: list[str], typed: str = "") -> tuple[bool, str]:
    """
    Runs Python in the given folder; returns whether it succeeded, and the last line it printed.
    `typed` is what the user would type (one answer per line), for programs that call input().
    """
    # UTF-8 also on Windows, where a program that prints Živojinović into a pipe would fail otherwise
    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    result = subprocess.run(
        [sys.executable, *arguments], cwd=folder, env=env, input=typed, capture_output=True, text=True,
        encoding="utf-8", timeout=300,
    )
    output = (result.stdout + result.stderr).strip().splitlines()
    return result.returncode == 0, output[-1] if output else ""


def main() -> int:
    results = []  # (name of the sample, "ok" / "FAILED" / "skipped", details)

    with tempfile.TemporaryDirectory() as temporary:
        samples = Path(temporary) / "teaching-samples"
        shutil.copytree(ROOT / "teaching-samples", samples, ignore=shutil.ignore_patterns("__pycache__", "*.db"))
        # next to teaching-samples, as in the repository: some solutions use the databases of module 05
        exercises = Path(temporary) / "exercises"
        shutil.copytree(ROOT / "exercises", exercises, ignore=shutil.ignore_patterns("__pycache__", "*.db"))

        def record(folder: Path, ok: bool, details: str) -> None:
            results.append((str(folder.relative_to(samples)), "ok" if ok else "FAILED", details))

        # --- the programs of the introduction to Python, with the answers they ask for
        intro = samples / "02-python-intro"
        for script, typed in [
            ("01_hello.py", ""),
            ("02_variables.py", ""),
            ("03_input.py", "Ana\n3\n1250\n"),
            ("04_if.py", "77\n"),
            ("05_loops.py", ""),
            ("06_lists.py", ""),
            ("07_dictionaries.py", "pen\n"),
            ("08_functions.py", ""),
            ("09_modules.py", ""),
            ("10_errors.py", "abc\n"),
            ("11_shopping_list.py", "a\nnotebook\n1250\na\npen\n12,5\n120\ns\nx\nq\n"),
        ]:
            ok, details = run(intro, [script], typed=typed)
            results.append((f"02-python-intro/{script}", "ok" if ok else "FAILED", "" if ok else details))

        # --- the programs of the lecture on procedural programming
        procedural = samples / "02-python-procedural"
        for script, typed in [
            ("01_statements.py", ""),
            ("02_numbers.py", ""),
            ("03_texts.py", ""),
            ("04_convert.py", "12\n"),
            ("05_branching.py", "150\ncircle\n2\n\n"),
            ("06_loops.py", "10\n"),
            ("07_functions.py", ""),
            ("08_global.py", "i\ni\ns\nq\n"),
            ("09_guessing.py", "50\n" * 7),
            ("10_modules.py", ""),
            ("11_lists.py", ""),
            ("12_tuples_dictionaries.py", ""),
            ("13_data_classes.py", ""),
            ("14_from_json.py", ""),
        ]:
            ok, details = run(procedural, [script], typed=typed)
            results.append((f"02-python-procedural/{script}", "ok" if ok else "FAILED", "" if ok else details))

        # --- programs that are not web applications
        for script in [
            "05-python-db-sqlite/database/create_databases.py",
            "05-python-db-sqlite/01-sqlite-with-sql/main.py",
        ]:
            path = samples / script
            ok, details = run(path.parent, [path.name])
            results.append((script, "ok" if ok else "FAILED", "" if ok else details))

        # --- web applications: every folder with a main.py that creates a FastAPI application
        applications = sorted(
            p.parent for p in samples.rglob("main.py") if "FastAPI(" in p.read_text(encoding="utf-8")
        )
        for folder in applications:
            ok, details = run(folder, ["-c", CHECK_APPLICATION])
            record(folder, ok, details)

        # --- the solutions of the assignments: programs, with the answers they ask for
        # (the film catalogue works next to the database VanityFair02, as its README says)
        vanity_fair_02_folder = samples / "05-python-db-sqlite/database/VanityFair02"
        shutil.copy(exercises / "05-03-sqlite/film_catalogue.py", vanity_fair_02_folder)
        for script, path, typed in [
            ("02-01-python-intro/exam_results.py", exercises / "02-01-python-intro/exam_results.py",
             "Ana\n93\nMarko\nabc\n47\nIvana\n78\n\n"),
            ("02-02-python-procedural/report.py", exercises / "02-02-python-procedural/report.py", ""),
            ("05-03-sqlite/film_catalogue.py", vanity_fair_02_folder / "film_catalogue.py", "l\nq\n"),
        ]:
            ok, details = run(path.parent, [path.name], typed=typed)
            results.append((f"exercises/{script}", "ok" if ok else "FAILED", "" if ok else details))

        # --- SQL scripts: on a new database, or on a course database built above
        vanity_fair_02 = samples / "05-python-db-sqlite/database/VanityFair02/VanityFair02.db"
        for scripts, database in [
            (["05-01-relational-model/create-tables.sql", "05-01-relational-model/insert-data.sql"], ":memory:"),
            (["05-02-sql/screening.sql", "05-02-sql/queries.sql"], vanity_fair_02),
        ]:
            # closing() closes the connection at the end: on Windows an open database file cannot be deleted
            try:
                with closing(sqlite3.connect(database)) as connection:
                    for script in scripts:
                        connection.executescript((exercises / script).read_text(encoding="utf-8"))
                ok, details = True, ""
            except sqlite3.Error as error:
                ok, details = False, f"{script}: {error}"
            results.append((f"exercises/{Path(scripts[0]).parent} (SQL)", "ok" if ok else "FAILED", details))

        # --- applications
        for main in sorted(exercises.rglob("main.py")):
            if "FastAPI(" in main.read_text(encoding="utf-8"):
                ok, details = run(main.parent, ["-c", CHECK_APPLICATION])
                results.append((f"exercises/{main.parent.relative_to(exercises)}", "ok" if ok else "FAILED", details))

    # --- the downloads: every archive of the folder downloads must hold the current files of its samples
    check = subprocess.run([sys.executable, str(ROOT / "tools" / "make_zips.py"), "--check"], capture_output=True, text=True)
    last_line = check.stdout.strip().splitlines()[-1] if check.stdout.strip() else ""
    results.append(("downloads (the ZIP archives)", "ok" if check.returncode == 0 else "FAILED",
                    "" if check.returncode == 0 else last_line))

    width = max(len(name) for name, _, _ in results)
    for name, outcome, details in results:
        print(f"{name:<{width}}  {outcome:<8} {details}")
    failed = [name for name, outcome, _ in results if outcome == "FAILED"]
    print(f"\n{len(results)} samples, {len(failed)} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
