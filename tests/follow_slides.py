"""
Follows the slides of the lectures like a student: copies every piece of code into its file, and checks
that the result is the sample of the step.

    python tests/follow_slides.py

On the slides every piece of code that has to be copied has a label above it: the name of the file, and what
to do with the code, for example

    **`main.py`** - the whole file
    **`main.py`** - replace the function `index`
    **`main.py`** - add below the function `index`

(the list of everything that a label can say is in the function change). Code without a label is only an
explanation. The slides of a step start with a title like "Step 03: ..."; its application must be equal to the
folder 03-... of the samples, without regard to empty lines and to the description at the beginning of a
program. The solution of every exercise is followed in the same way, and compared with the folder exercise-...

Run it after changing a lecture or its samples.
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# for every lecture: the samples of its steps, the solutions of its exercises, what the application of the
# steps starts from, and what an exercise starts with: files copied from the application of the steps ("*" - all)
LECTURES = [
    {
        "lecture": "03-01-fastapi-jinja2",
        "steps": "teaching-samples/03-python-fastapi/shopping-list",
        "exercises": "exercises/03-01-fastapi-jinja2",
        "start": None,
        "copied": {
            1: ["*"],
            3: ["static/site.css", "templates/layout.html", "templates/menu.html"],
            5: ["templates/error.html"],
        },
    },
    {
        "lecture": "05-01-databases-sql",
        "steps": "teaching-samples/05-python-db-sqlite",
        "exercises": "exercises/05-01-databases-sql",
        "start": "teaching-samples/03-python-fastapi/shopping-list/08-add-post",
        "copied": {3: ["*"], 4: ["*"]},
    },
]

LABEL = re.compile(r"\*\*`([^`]+)`\*\* - (.+)")
Application = dict[str, str]  # the name of a file -> its text


def read_folder(folder: Path) -> Application:
    files = {}
    for path in sorted(folder.rglob("*")):
        if path.is_file() and "__pycache__" not in path.parts and path.suffix in {".py", ".html", ".css", ".sql"}:
            files[path.relative_to(folder).as_posix()] = path.read_text(encoding="utf-8")
    return files


def simple(text: str) -> list[str]:
    """The lines that are compared: without the description of the program, and without empty lines."""
    text = re.sub(r'\A""".*?"""\n', "", text, flags=re.S)
    return [line.rstrip() for line in text.splitlines() if line.strip()]


def pieces(slide: str):
    """The labelled pieces of code of a slide: (file, what to do, code, is it under a button "The whole ...")."""
    lines = re.split(r"^Note:", slide, maxsplit=1, flags=re.M)[0].splitlines()
    under_button = False
    for number, line in enumerate(lines):
        if line.startswith('<details class="file">'):
            under_button = True
        elif line.startswith("</details>"):
            under_button = False
        label = LABEL.fullmatch(line.strip())
        if label and lines[number + 1 : number + 2] == [""] and lines[number + 2].startswith("```"):
            code = []
            for code_line in lines[number + 3 :]:
                if code_line.startswith("```"):
                    break
                code.append(code_line)
            yield label.group(1), label.group(2), "\n".join(code), under_button


def function(text: str, name: str) -> re.Match:
    """The place of a function in a program: from its route (the line with @) to its last line."""
    found = re.search(rf"^(?:@[^\n]*\n)?def {name}\(.*?(?=\n\n\n|\s*\Z)", text, flags=re.S | re.M)
    if not found:
        raise ValueError(f"there is no function {name}")
    return found


def line_like(text: str, line: str) -> re.Match:
    """The place of a line in a file; ... in the label stands for any text."""
    pattern = re.escape(line).replace(re.escape("..."), "[^\n]*")
    found = list(re.finditer(rf"^ *{pattern}$", text, flags=re.M))
    if len(found) != 1:
        raise ValueError(f"the line {line} is there {len(found)} times")
    return found[0]


def change(text: str, what: str, code: str) -> str:
    """Does what the label says: returns the text of the file with the new code in its place."""
    names = re.findall(r"`([^`]+)`", what)
    if what.startswith("the whole file"):
        return code + "\n"
    if what.startswith("add below the function"):
        end = function(text, names[0]).end()
        return text[:end] + "\n\n\n" + code + text[end:]
    if what.startswith("add above the function"):
        start = function(text, names[0]).start()
        return text[:start] + code + "\n\n\n" + text[start:]
    if what.startswith("add above the last line"):
        head, last = text.rstrip().rsplit("\n", 1)
        if last != names[0]:
            raise ValueError(f"the last line is {last}")
        return f"{head}\n{code}\n{last}\n"
    if what.startswith("add below the line"):
        end = line_like(text, names[0]).end()
        return text[:end] + "\n" + code + text[end:]
    if what.startswith("add above the line"):
        start = line_like(text, names[0]).start()
        return text[:start] + code + "\n" + text[start:]
    if what.startswith("replace the function"):
        place = function(text, names[0])
        return text[: place.start()] + code + text[place.end() :]
    if what.startswith("replace the beginning, above"):
        start = re.search("^" + re.escape(names[0].removesuffix("...")), text, flags=re.M).start()
        return code + "\n\n" + text[start:]
    if what.startswith("replace the line"):
        place = line_like(text, names[0])
        return text[: place.start()] + code + text[place.end() :]
    if what.startswith("replace `"):  # from the first variable to the end of the last function, or of the list
        start = re.search(rf"^{names[0]} = ", text, flags=re.M).start()
        end = function(text, names[-1]).end() if "function" in what else text.index("\n]", start) + 2
        return text[:start] + code + text[end:]
    raise ValueError(f"what does this label mean: {what}")


def differences(application: Application, folder: Path) -> list[str]:
    """What is different between the application that came from the slides, and the folder with the sample."""
    sample = read_folder(folder)
    found = [f"{name} is only in the sample" for name in sample.keys() - application.keys()]
    found += [f"{name} is only on the slides" for name in application.keys() - sample.keys()]
    for name in sorted(sample.keys() & application.keys()):
        if simple(sample[name]) != simple(application[name]):
            pairs = zip(simple(application[name]) + ["(the end)"], simple(sample[name]) + ["(the end)"])
            here, there = next((a, b) for a, b in pairs if a != b)
            found.append(f"{name}: the slides have  {here.strip()}  and the sample  {there.strip()}")
    return found


def follow(lecture: dict) -> list[tuple[str, list[str]]]:
    """Follows one lecture; returns what was checked, with the problems that were found."""
    deck = (ROOT / "presentations" / f"{lecture['lecture']}.md").read_text(encoding="utf-8")
    steps = {folder.name[:2]: folder for folder in (ROOT / lecture["steps"]).iterdir() if folder.is_dir()}
    shown: Application = read_folder(ROOT / lecture["start"]) if lecture["start"] else {}
    own: Application = {}  # the application of the exercises
    results, problems, step = [], [], None

    def finish_step() -> None:
        nonlocal problems
        if step:
            results.append((f"{lecture['lecture']}, step {step}", problems + differences(shown, steps[step])))
        problems = []

    for slide in deck.split("\n---\n"):
        title = next((line.removeprefix("## ") for line in slide.splitlines() if line.startswith("## ")), "")
        new_step = re.match(r"Step (\d\d):", title)
        exercise = re.match(r"Exercise (\d+):", title)
        if new_step:
            finish_step()
            step = new_step.group(1)
        application, found = shown, problems
        if exercise:
            application, found = own, []
            for name in lecture["copied"].get(int(exercise.group(1)), []):
                if name == "*":
                    own = application = dict(shown)
                else:
                    own[name] = shown[name]
        for file, what, code, under_button in pieces(slide):
            try:
                if not under_button:
                    application[file] = change(application.get(file, ""), what, code)
                elif simple(application[file]) != simple(code):
                    found.append(f"{title}: the button shows another {file}")
            except (ValueError, AttributeError, KeyError) as error:
                found.append(f"{title}: {file} - {what}: {error}")
        if exercise:
            folder = ROOT / lecture["exercises"] / f"exercise-{exercise.group(1)}"
            if folder.exists():
                results.append((f"{lecture['lecture']}, {title}", found + differences(own, folder)))
            elif found:
                results.append((f"{lecture['lecture']}, {title}", found))
    finish_step()
    missing = [folder.name for number, folder in steps.items() if not any(name.endswith(f"step {number}") for name, _ in results)]
    if missing:
        results.append((f"{lecture['lecture']}, the steps", [f"not on the slides: {', '.join(missing)}"]))
    return results


def main() -> int:
    results = [result for lecture in LECTURES for result in follow(lecture)]
    for name, problems in results:
        print(f"{name:<75} {'FAILED' if problems else 'ok'}")
        for problem in problems:
            print(f"    {problem}")
    failed = sum(1 for _, problems in results if problems)
    print(f"\n{len(results)} steps and exercises, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
