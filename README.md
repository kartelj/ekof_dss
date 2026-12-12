# Developing Software Solutions - Python edition

Lectures and teaching samples for the course **Developing Software Solutions**:
how web applications work and how to build one - from an HTML page to a complete system:
a web application with a database.

**The course page - all the lectures and samples, readable here on GitHub: [index.md](index.md)**

This is a Python edition of the course that was originally taught with C#, Blazor,
ASP.NET and SQL Server ([github.com/ekof-dss](https://github.com/ekof-dss), by Vladimir Filipović).
The structure of the course follows the original, with two differences: Python itself (module 02) comes
before the first web application, and the complete system is a web application with a database, without a
RESTful service. The technologies are:

| Topic | Original course | This edition |
|---|---|---|
| Web pages | HTML, CSS, Bootstrap | HTML, CSS, Bootstrap (unchanged) |
| Programming language | C# | Python |
| Interactive pages | Blazor (code runs in the browser) | FastAPI + Jinja2 templates (code runs on the server) |
| RESTful services | ASP.NET Web API | - |
| Working with the database | Entity Framework | SQL, with the module `sqlite3` of Python |
| Database | SQL Server, Supabase | SQLite |

## What is in this repository

| Part of the course | Lectures (`presentations/`) | Samples (`teaching-samples/`) |
|---|---|---|
| Web | `01-01-client-server-web`, `01-02-html`, `01-03-css`, `01-04-bootstrap` | `01-html-css-bootstrap` |
| Python | `02-01-python-intro` | `02-python-intro` |
| Web applications in Python | `03-01-fastapi-jinja2` | `03-python-fastapi`, `04-python-fastapi-actors` |
| Databases | `05-01-databases-sql` | `05-python-db-sqlite` |
| The complete system | | `06-python-fastapi-sqlite` |

Other files: `index.md` is the home page of the course, `project.md` the project of the course, `downloads/` holds
one ZIP archive of the samples for every module, `exercises/` the solutions of the assignments and exercises,
`requirements.txt` lists the Python packages, `tests/` checks that all the samples work and that the code of the slides
leads to them, `tools/make_zips.py` makes the archives of `downloads/`, and `tools/take_screenshots.py` takes the
screenshots of the lectures.

## Getting started

The first lecture shows these steps on slides (*The course on your computer*).

1. **Install Python 3.12 or newer** from [python.org](https://www.python.org/downloads/) (on Windows tick
   *Add python.exe to PATH*), and [Visual Studio Code](https://code.visualstudio.com) with its extension *Python*.
2. **Download the samples of the module** - one ZIP archive per module, from the course page
   [kartelj.github.io/ekof_dss](https://kartelj.github.io/ekof_dss/) (the column *Download*), e.g.
   `01-html-css-bootstrap.zip` - and unzip it (Windows: right click - *Extract All...*, macOS: double click).
   The result is one folder with everything that the module needs. Download each archive when its module starts:
   you get its latest version.
3. **Open the folder** in VS Code (*File - Open Folder...*: the folder with `requirements.txt` in it), and open
   a terminal (*Terminal - New Terminal*).
4. **Install the packages**, once - they go into Python itself, and every folder can use them:

```text
python -m pip install -r requirements.txt
```

On some systems the command is `python3` instead of `python`. The programs of module 02 need no packages.
The `requirements.txt` of an archive names only the packages that its module uses, without versions: pip
installs their newest versions that work with your Python. The next modules use the same packages; running the
line again in their folders does no harm. If pip answers *externally-managed-environment* (macOS with Python
from Homebrew, Linux), install Python from python.org and use that one.

The whole course - lectures, all the samples and the solutions - is this repository: on GitHub the green button
**Code**, then **Download ZIP**, or `git clone`. The samples are then in the folder `teaching-samples`.

## Running the samples

A web application is a folder with a file `main.py`. Start it in that folder:

```text
python main.py
```

In module 01 that folder is the folder of the module itself. In module 03 it is the folder of the module (a larger
application), or a step of the shopping list - go there first, e.g. `cd shopping-list/01-first-page`. In modules
04, 05 and 06 a sample is a sub-folder of the module, e.g. `cd 05-actor-delete` in the folder of module 04.

An application with a database - modules 05 and 06 - needs its database first. This makes it, or makes it again with
the first data:

```text
python create_database.py
```

Then open `http://localhost:8000`. Stop a program with `Ctrl+C`.
While a program is running, it restarts by itself whenever you change and save one of its files.

| Sample | What it is | Address |
|---|---|---|
| `01-html-css-bootstrap` | static pages: HTML, CSS and Bootstrap samples | `localhost:8000` |
| `02-python-intro` | small programs, started by name: `python 01_hello.py` | (programs for the terminal) |
| `03-python-fastapi/shopping-list/01...08` | the application of the lecture: the shopping list, built in 8 steps | `localhost:8000` |
| `03-python-fastapi` | Python, shown through the pages of a small web application | `localhost:8000` |
| `04-python-fastapi-actors/01...05` | the actors application, built in 5 steps | `localhost:8000` |
| `05-python-db-sqlite/01...02` | the shopping list of module 03, with its items in a SQLite database | `localhost:8000` |
| `06-python-fastapi-sqlite/01...03` | the actors application, with its data in a SQLite database | `localhost:8000` |

Each module has its own `README.md` with the details.

## The lectures

The lectures are Markdown files (`presentations/*.md`), shown as slides in the browser.
The slides need a web server - Python has one. In the folder of the course type:

```text
python -m http.server 8080
```

and open `http://localhost:8080/presentations/`. Useful keys: arrows or space - next and previous slide,
`Esc` - overview of all the slides, `F` - full screen, `S` - speaker notes.

To get a lecture as a PDF, add `&print-pdf` to its address
(`.../presentations/slides.html?deck=01-02-html&print-pdf`) and print the page from the browser.

On GitHub the same files are shown as ordinary pages, one lecture per page.

The course is also a web site, published by GitHub Pages from the branch `main` (Settings - Pages - Deploy
from a branch - `main`, `/ (root)`): [kartelj.github.io/ekof_dss](https://kartelj.github.io/ekof_dss/).
The site is the repository as it is: `index.html` shows the course page `index.md`, with the lectures opening
as slides, and `presentations/` is the list of lectures. The empty file `.nojekyll` tells GitHub to publish the
files unchanged (without it, GitHub would turn the Markdown files into pages, and the slides could not load them).
Every push to `main` updates the site within a minute or two.

To change a lecture, edit its `.md` file: slides are separated by a line with three dashes
(`---`), and every slide starts with `## Title`. Code and the page it makes can stand side by side
in two columns - see the comment in `presentations/slides.css`.

The lectures `03-01-fastapi-jinja2` and `05-01-databases-sql` build an application on the slides: a student copies the
code, block by block, and has a working application after every step. The line above a block says where its code goes,
for example ``**`main.py`** - the whole file``, ``**`main.py`** - replace the function `index` `` or
``**`main.py`** - add below the function `index` ``. A block without such a line is only an explanation.
After changing such a lecture, run `python tests/follow_slides.py`: it does what a student does, and compares the
result with the samples and with the solutions of the exercises.

The pictures are in `presentations/images`: the diagrams are SVG files written by hand, the
screenshots (PNG) are taken by a program that starts the samples and opens their pages in a browser.
What it takes is described in `tools/screenshots/<lecture>.json`. After a change of a sample,
take the screenshots of the lectures that show it again:

```text
pip install -r tools/requirements.txt
python tools/take_screenshots.py 03-01-fastapi-jinja2
```

It uses Google Chrome if it is installed; otherwise first run `python -m playwright install chromium`.

## Checking the samples

```text
python tests/smoke_test.py
```

starts every sample and every solution (in a temporary copy) and requests its pages. Use it after changing
the samples. `requirements.txt` has no versions, so it is also worth running when new versions of the
packages come out.

It also checks that the archives of `downloads/` hold the current samples. After changing a sample,
make the archives again, and commit them together with the change:

```text
python tools/make_zips.py
```

A module that has not started yet can be changed freely: the students download its archive when it starts.

## License

The teaching samples are derived from the samples of the original course, which are licensed
under the GNU General Public License v3.0; this repository uses the same license (see `LICENSE`).
