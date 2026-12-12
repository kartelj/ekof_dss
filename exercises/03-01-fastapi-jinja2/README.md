# The exercises of the lecture on FastAPI and Jinja2

The solutions of the six exercises of the lecture
[Introduction to FastAPI and Jinja2](../../presentations/03-01-fastapi-jinja2.md). In all of them you build one
application of your own, `my-site`: a small site about films. Every exercise adds something to it, so every folder
here is the whole application after that exercise.

| Folder | What the application can do now | It practises |
|---|---|---|
| `exercise-1` | a home page with your favourite film, and the page *About* | steps 01 and 02: a route, a template, values |
| `exercise-2` | a list of films; the films before 2000 are marked as classics | steps 03 and 04: `for` and `if` |
| `exercise-3` | the same frame for both pages: a menu, a footer and a blue style | step 05: a layout, `static` |
| `exercise-4` | the page `/converter`: from euros to dinars | step 06: a `GET` form, `to_number` |
| `exercise-5` | a page for every film, and a page for errors | step 07: a value in the address |
| `exercise-6` | a form for a new film | step 08: a `POST` form |

The task, a picture of the result, and the button *Solution* are on the slides. If an exercise did not work for you,
copy the folder of its solution, and go on with the next one.

## Running a solution

In the folder of the solution, with the packages of the course installed (the first lecture):

```text
cd exercise-6
python main.py
```

Then open <http://localhost:8000>.

The larger assignment, a film site with a database, comes at the end of the lecture on databases:
[05-01-databases-sql](../05-01-databases-sql/).
