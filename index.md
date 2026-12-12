# Developing Software Solutions

**Python edition** - lectures and teaching samples

How web applications work, and how to build one: from a single HTML page to a complete system:
a web application with a database - all of it in Python.

The course is on GitHub, [github.com/kartelj/ekof_dss](https://github.com/kartelj/ekof_dss), where a click on a
lecture shows its slides as one page, and on the web site of the course,
[kartelj.github.io/ekof_dss](https://kartelj.github.io/ekof_dss/), where a click on a lecture opens it as slides.
A folder of samples shows its files and its description.
How to run the samples and how to show the lectures on your own computer is explained at the end of this page.

## Instructor

Aleksandar Kartelj, [aleksandar.kartelj@gmail.com](mailto:aleksandar.kartelj@gmail.com)

## Aim and objectives

The objective of the course is to develop and broaden student competences in the basic components of
information systems development, in development concepts in Python, in service oriented solutions and in
modern software architectures.

After the course, students are able to

- explain the basic components of information systems development and how the web works;
- write programs in Python;
- build dynamic web sites and applications with FastAPI, an open-source web framework for Python;
- describe data with simple classes (data classes), and apply modular programming;
- store data in a relational database and work with it from a program;
- build a complete system: a web application that keeps its data in a database.

## The course

| Module | Topic | Lectures | Samples | Download |
|---|---|---|---|---|
| 01 | The web: HTTP, HTML, CSS, Bootstrap | 4 | [01-html-css-bootstrap](teaching-samples/01-html-css-bootstrap/) | [01-html-css-bootstrap.zip](https://kartelj.github.io/ekof_dss/downloads/01-html-css-bootstrap.zip) |
| 02 | Python: from the basics to data classes | 1 | [02-python-intro](teaching-samples/02-python-intro/) | [02-python-intro.zip](https://kartelj.github.io/ekof_dss/downloads/02-python-intro.zip) |
| 03 | Web applications with FastAPI and Jinja2 | 1 | [03-python-fastapi](teaching-samples/03-python-fastapi/) | [03-python-fastapi.zip](https://kartelj.github.io/ekof_dss/downloads/03-python-fastapi.zip) |
| 04 | One application, built step by step | - | [04-python-fastapi-actors](teaching-samples/04-python-fastapi-actors/) | [04-python-fastapi-actors.zip](https://kartelj.github.io/ekof_dss/downloads/04-python-fastapi-actors.zip) |
| 05 | Databases and SQL, with SQLite | 1 | [05-python-db-sqlite](teaching-samples/05-python-db-sqlite/) | [05-python-db-sqlite.zip](https://kartelj.github.io/ekof_dss/downloads/05-python-db-sqlite.zip) |
| 06 | The complete system: web application + database | - | [06-python-fastapi-sqlite](teaching-samples/06-python-fastapi-sqlite/) | [06-python-fastapi-sqlite.zip](https://kartelj.github.io/ekof_dss/downloads/06-python-fastapi-sqlite.zip) |

**Download** the archive of a module when the module starts: unzipped, it is one folder with everything that the
module needs - its samples and the list of the packages that they use. The column *Samples* shows the same files
here, on GitHub.

### 01 - The web

How a browser and a web server talk to each other, and the three languages of a web page: HTML for the content,
CSS for the look, and Bootstrap - a ready-made style sheet - for pages that adapt to every screen.

- Lectures:
  [Introduction to web applications and the HTTP protocol](presentations/01-01-client-server-web.md) ·
  [Introduction to HTML](presentations/01-02-html.md) ·
  [Introduction to CSS](presentations/01-03-css.md) ·
  [Introduction to Bootstrap](presentations/01-04-bootstrap.md)
- Samples: [01-html-css-bootstrap](teaching-samples/01-html-css-bootstrap/) - static pages, shown by a small
  Python web server; download: [01-html-css-bootstrap.zip](https://kartelj.github.io/ekof_dss/downloads/01-html-css-bootstrap.zip)

### 02 - Python

The language, with small programs that run in the terminal. First the basics: variables and types, input,
decisions, loops, lists, dictionaries, functions, modules and errors - no previous programming is assumed.
Then global variables and type hints, which the web applications need, and a few pieces for larger programs:
tables, tuples, and data classes - records with named fields.

- Lecture: [Introduction to Python](presentations/02-01-python-intro.md)
- Samples: [02-python-intro](teaching-samples/02-python-intro/) - short programs in the order of the lecture,
  one topic each, with a complete small program (a shopping list) after the basics; download:
  [02-python-intro.zip](https://kartelj.github.io/ekof_dss/downloads/02-python-intro.zip)

### 03 - Web applications with FastAPI

A web page made by a Python program, at the moment of the request: routes and functions with FastAPI,
HTML templates with Jinja2, forms, and the state of an application. The lecture builds one application step by
step: the shopping list of module 02, now as a web page. All the code is on the slides, so you can copy it and build
the same application during the lecture.

- Lecture: [Introduction to FastAPI and Jinja2](presentations/03-01-fastapi-jinja2.md)
- Samples: [03-python-fastapi](teaching-samples/03-python-fastapi/) - the shopping list of the lecture, in eight
  steps (the folder `shopping-list`), and one larger application with a small page for every topic of module 02;
  download: [03-python-fastapi.zip](https://kartelj.github.io/ekof_dss/downloads/03-python-fastapi.zip)

### 04 - One application, step by step

*Vanity Fair*, a list of actors, built in five small steps: a table of the actors, a page for every actor, adding,
changing and deleting. Every step is a complete application, with the whole program in one file.
The lecture of module 03 explains the ideas that the steps use; what is new - a form that already shows the values -
is described in the [README](teaching-samples/04-python-fastapi-actors/README.md) of the module.

- Samples: [04-python-fastapi-actors](teaching-samples/04-python-fastapi-actors/); download: [04-python-fastapi-actors.zip](https://kartelj.github.io/ekof_dss/downloads/04-python-fastapi-actors.zip)

### 05 - Databases

What a web application needs to keep its data in a database: tables and keys, the SQL that reads and changes
the data, and SQLite - a whole database in one file, used from Python.

- Lecture: [Introduction to databases and SQL](presentations/05-01-databases-sql.md)
- Samples: [05-python-db-sqlite](teaching-samples/05-python-db-sqlite/) - the shopping list of module 03, with
  its items in a database, in two steps; download: [05-python-db-sqlite.zip](https://kartelj.github.io/ekof_dss/downloads/05-python-db-sqlite.zip)

### 06 - The complete system

Everything together: the actors application of module 04 keeps its data in a SQLite database. The browser talks
to the web application, and the web application talks to the database.
It works as the shopping list of the lecture [Introduction to databases and SQL](presentations/05-01-databases-sql.md),
and it is the closest example for the [project](project.md).

- Samples: [06-python-fastapi-sqlite](teaching-samples/06-python-fastapi-sqlite/) - the actors application with a
  database, in three steps; download: [06-python-fastapi-sqlite.zip](https://kartelj.github.io/ekof_dss/downloads/06-python-fastapi-sqlite.zip)

## How the course is passed

The course is passed with a homework and a project during the semester, and a final exam.

| Part | What it is | Modules | Points |
|---|---|---|---|
| Homework | a personal web presentation: a small site about yourself, made with HTML, CSS and Bootstrap, in a GitHub repository of your own and published with GitHub Pages | 01 | 20 |
| Project | [My budget](project.md): a complete system - a web application with a database - in a GitHub repository of your own; everybody makes the same application, and everybody works alone | 02 - 06 | 40 |
| Final exam | in the computer room of the Faculty, at the computer | the whole course | 40 |

The exercises in the lectures and the assignments at their end are for practice: they are not graded, and their
solutions are public.

The homework and the project are the pre-exam obligations, together 60 points; the final exam brings the other 40.
The final grade comes from the sum of the points, out of 100:

| Points | 0 - 50 | 51 - 60 | 61 - 70 | 71 - 80 | 81 - 90 | 91 - 100 |
|---|---|---|---|---|---|---|
| Grade | 5 (failed) | 6 | 7 | 8 | 9 | 10 |

## Literature

The lectures, the samples and the exercises of the course are its main material. These books and pages go further.

**Books**

- Jon Duckett: *HTML and CSS: Design and Build Websites*, Wiley, 2011 - module 01.
- Eric Matthes: *Python Crash Course*, 3rd edition, No Starch Press, 2023 - modules 02 and 03.
- Bill Lubanovic: *FastAPI: Modern Python Web Development*, O'Reilly, 2023 - modules 03, 04 and 06.
- Alan Beaulieu: *Learning SQL*, 3rd edition, O'Reilly, 2020 - module 05.

**Free on the web**

- The web: [MDN - Learn web development](https://developer.mozilla.org/en-US/docs/Learn_web_development) (HTML and CSS),
  [MDN - HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP),
  [Bootstrap 4.5 documentation](https://getbootstrap.com/docs/4.5/getting-started/introduction/)
- Python: [The Python Tutorial](https://docs.python.org/3/tutorial/),
  Al Sweigart: [Automate the Boring Stuff with Python](https://automatetheboringstuff.com/) (a whole book, free to read online),
  [Python in Visual Studio Code](https://code.visualstudio.com/docs/python/python-tutorial)
- Web applications: [FastAPI tutorial](https://fastapi.tiangolo.com/tutorial/),
  [Jinja templates](https://jinja.palletsprojects.com/en/stable/templates/)
- Databases: [SQLite](https://www.sqlite.org/docs.html),
  [the module sqlite3](https://docs.python.org/3/library/sqlite3.html)

## Working with the course

**Getting started.** Install Python 3.12 or newer and Visual Studio Code, once. For every module, download the
archive of its samples (the column *Download* in the table above), unzip it, and open the folder in VS Code; in its
terminal install the packages of the course - once, at the beginning: `python -m pip install -r requirements.txt`. The first lecture shows every step on its
slides (*The course on your computer*), and the [README](README.md) lists them too. A sample is then started with
`python main.py` in its folder (the programs of module 02 with `python` and the name of the file).

**The lectures as slides.** On GitHub a lecture is shown as one long page; as slides, the lectures are on the
web site of the course: [kartelj.github.io/ekof_dss/presentations](https://kartelj.github.io/ekof_dss/presentations/).
To show them from your own computer (e.g. without the internet, or after a change), start a web server in the folder
of the course and open the list of lectures:

```text
python -m http.server 8080
```

`http://localhost:8080/presentations/` - keys: arrows or space for the next slide, `Esc` for an overview of all the
slides, `F` for full screen, `S` for the speaker notes.

**Exercises.** The lectures and the practice go together: after every topic a lecture has an exercise on what it
has shown so far (the slides with a green title; the button *Solution* shows a solution, on GitHub it is a section
that opens with a click), and at the end of a lecture is a larger assignment. The solutions of the assignments, and of
the exercises that are whole applications, are in the folder [exercises](exercises/).

## About

This is a Python edition of the course *Developing Software Solutions*, originally taught with C#, Blazor,
ASP.NET and SQL Server: [github.com/ekof-dss](https://github.com/ekof-dss) (by Vladimir Filipović).
The structure of the course follows the original; the lectures are written anew for Python.

The teaching samples are derived from the samples of the original course and are licensed under the
GNU General Public License v3.0 - see [LICENSE](LICENSE).
