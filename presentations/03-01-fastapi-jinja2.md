# Introduction to FastAPI and Jinja2

Developing Software Solutions

---

## From static to dynamic pages

> Until now a page was a file. From now on a Python program makes it.

- Until now our pages were **static**: HTML files that the server sends exactly as they are stored on the disk.
- With HTML and CSS alone, a page cannot calculate anything, and it cannot show data that changes: a list that grows, a total, the answer to a question.
- A **dynamic** page is made by a **program on the server**, at the moment of the request. From now on we write such programs - in Python.
- The program runs **on the server**. The browser receives only the finished HTML: *View page source* shows no Python.

Note:
Static and dynamic content were introduced in the first lecture.
Demonstration: start step 08 of the shopping list, add an item, and look at the source of the page. The new item is simply written in the HTML.

---

## What we will build: the shopping list, on the web

> In module 02 the shopping list was a program in the terminal. Now the same list becomes a web page.

<div class="columns"><div>

- The same data: a list of dictionaries with a `"name"` and a `"price"`, and the total from the same loop.
- The page shows the list, checks a budget, has a page for every item, and a form for a new item.
- We write it together, in **eight small steps**. After every step the application works, and every step adds **one** new idea.

</div><div>

![The finished shopping list in the browser: a menu, four items with links, the total, a form for the budget and a form for a new item](images/fastapi-add-post.png)

</div></div>

Note:
The shopping list of module 02 is the sample 11_shopping_list.py of 02-python-intro: the commands add and show, and the items as dictionaries with a name and a price.

---

## How to follow this lecture

> The whole application is on the slides. Copy every piece into its file, save it, and try it.

Make a folder for this lecture, for example `lecture-03`, and open it in VS Code: *File > Open Folder*. Above the code stands the name of its file, and what to do with the code:

| Above the code | What to do |
|---|---|
| **`main.py`** - the whole file | make this file, or replace everything that is in it |
| **`main.py`** - replace the function `index` | put the code in the place of the old function |
| **`main.py`** - add below the function `index` | put the code there, and leave the rest of the file as it is |

- *Copy* is in the corner of the code, when the mouse is over it. Then **save** the file: Ctrl+S.
- Something does not work? The button *The whole main.py* shows the file as it is after that slide: copy all of it.
- Code **without** the name of a file only explains something. There is nothing to copy.

Note:
Students who come late, or whose application does not work, continue with the folder of the previous step from the archive 03-python-fastapi.zip of the course page.

---

## Eight steps

| Step | What the application can do now | What is new |
|---|---|---|
| `01-first-page` | show a page at an address | a route, a function, a template |
| `02-values` | show values from Python | `{{ ... }}`, the dot, filters |
| `03-list-for` | show the whole list, and its total | `{% for %}` |
| `04-if` | mark the expensive items | `{% if %}` |
| `05-layout` | give all the pages the same frame, and a look | a layout: `extends`, `block`, `include`; a style sheet |
| `06-budget-get` | check a budget that the user types | a `GET` form: a value in the address |
| `07-item-path` | show a page for every item | a value in the path; a page for errors |
| `08-add-post` | add an item, clear the list | a `POST` form; a global variable; Post/Redirect/Get |

We work in one folder, `shopping-list`. The application after every step is also in `03-python-fastapi.zip`, from the page of the course, in the folder `shopping-list`.

Note:
Steps 02 to 05 are about templates: what the page shows. Steps 06 to 08 are about the values that the user sends.
To see what a step has changed, compare its folder with the previous one (in VS Code: select both files, right click, Compare Selected).

---

## The tools

> A web application needs more than the Python of module 02. Three packages do the common work for us.

| Tool | What it does for us |
|---|---|
| **Python** | the programming language in which we write our programs |
| **FastAPI** | a web framework: it finds the function for each request, and gives it the values |
| **Uvicorn** | the web server program: it receives the requests and passes them to FastAPI |
| **Jinja2** | a template engine: it fills HTML templates with values |

Python is installed from `python.org`. The others are Python *packages*, installed with `pip`, in the terminal (VS Code: *Terminal > New Terminal*):

```bash
python -m pip install fastapi uvicorn jinja2 python-multipart
```

Note:
The packages were installed in the first lecture. Running the line again does no harm: what is installed already is only checked. They are installed into Python itself, so they are there for every folder.
python-multipart is a small package that FastAPI needs for reading the data of forms (step 08). On macOS the command is python3 -m pip.
A framework is a library that does the common work of one kind of programs. We do not call it: it calls our functions at the right moment.

---

## Step 01: an application is a folder

> We start with the smallest application that shows a page: one Python file, and the pages in a folder of their own.

```text
shopping-list/
    main.py
    templates/
        index.html
        about.html
```

- `main.py` is the program: the application.
- `templates` holds the HTML of the pages. Such a file is called a **template**.
- We make these three files on the next two slides. In VS Code: the button *New File*, and then the whole path, for example `shopping-list/templates/index.html`. The folders are made too.

Note:
The folder must be called templates: main.py will look for it under this name.
The folder shopping-list is inside the folder lecture-03 that is open in VS Code.

---

## The pages: two templates

> In this step the templates are plain HTML, as in module 01: two pages, with links to each other.

<div class="columns"><div>

**`templates/index.html`** - the whole file

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <title>Shopping list</title>
</head>
<body>
    <h1>Shopping list</h1>
    <p>Soon the things to buy will be here.</p>
    <p><a href="/about">About this application</a></p>
</body>
</html>
```

</div><div>

**`templates/about.html`** - the whole file

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <title>About</title>
</head>
<body>
    <h1>About</h1>
    <p>A small web application, made in the DSS course.</p>
    <p><a href="/">Back to the list</a></p>
</body>
</html>
```

</div></div>

Note:
The links lead to / and /about. These are not names of files: they are the addresses that main.py will answer.

---

<!-- .slide: class="listing" -->
## The program: `main.py`

**`main.py`** - the whole file. The next three slides explain it

```python
from pathlib import Path

import uvicorn
from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates

BASE_DIR = Path(__file__).parent  # the folder of this file

app = FastAPI()  # the application
templates = Jinja2Templates(directory=BASE_DIR / "templates")  # the templates of the pages


@app.get("/")
def index(request: Request):
    return templates.TemplateResponse(request, "index.html")


@app.get("/about")
def about(request: Request):
    return templates.TemplateResponse(request, "about.html")


if __name__ == "__main__":
    uvicorn.run("main:app", port=8000, reload=True)
```

Note:
The students do not have to understand every name of the beginning. It is copied from one application to the next.

---

## Start the application

> The last two lines of `main.py` start a web server: a program that runs, and waits for the requests of the browser.

<div class="columns"><div>

In the terminal:

```bash
cd shopping-list
python main.py
```

It answers, among other things:

```text
Uvicorn running on http://127.0.0.1:8000
(Press CTRL+C to quit)
```

Open `http://localhost:8000` in the browser.

</div><div>

![The page of step 01 at localhost:8000: the heading Shopping list, one sentence, and the link About this application](images/fastapi-first-page.png)

</div></div>

- `localhost` (or `127.0.0.1`) is *this computer*, `8000` is the port of our server. The terminal shows a line for every request.
- `reload=True`: when `main.py` is saved, the program starts again by itself. **Ctrl+C** stops it.

Note:
On macOS the command is python3 main.py.
Only one application can use the port 8000. Stop the running one with Ctrl+C before the next one is started. Otherwise the new one usually stops with the message "address already in use"; if there is no message, the browser keeps showing the old application.
The line "GET /favicon.ico ... 404 Not Found": the browser asks for a small picture for its tab, and our application has none.
A changed template needs no restart: it is read again at the next request.
if __name__ == "__main__" : the two lines run when the file is started with python main.py. "main:app" means: the variable app of the file main.py.

---

## `main.py`: the beginning

> The beginning is the same in all the applications of this course.

```python
from pathlib import Path

import uvicorn
from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates

BASE_DIR = Path(__file__).parent  # the folder of this file

app = FastAPI()  # the application
templates = Jinja2Templates(directory=BASE_DIR / "templates")  # the templates of the pages
```

- The `import` lines take what we need from the packages - as `import random` in module 02.
- `app` is **the application**: it keeps all the addresses that it answers.
- `templates` is **the template engine**: it reads the folder `templates`, next to `main.py`.

Note:
Path(__file__).parent is the folder of main.py, so the templates are found also when the program is started from another folder.

---

## `main.py`: a route and its function

> A page of a web application is a Python function. A **route** tells FastAPI which address leads to which function.

```python
@app.get("/")
def index(request: Request):
    return templates.TemplateResponse(request, "index.html")


@app.get("/about")
def about(request: Request):
    return templates.TemplateResponse(request, "about.html")
```

- `@app.get("/")` is a route: when a `GET` request for the address `/` arrives, FastAPI calls the function below it.
- `def index(...)` is an ordinary function, as in module 02. Its name is our choice: FastAPI looks only at the route.
- `TemplateResponse(request, "index.html")` is the **answer**: the page from `templates/index.html`.

Note:
request is the request that has arrived. FastAPI gives it to the function, and the function passes it on to the template.
We never call index() ourselves: FastAPI calls it, every time the request arrives.
The line with @ (a decorator) registers the function below it for the address. It is enough to know what it does.
An address without a route, for example localhost:8000/contact, is answered by FastAPI itself: {"detail":"Not Found"}.
Demonstration: change the text of templates/index.html, save it, and refresh the page. Then look at View page source (Ctrl+U): it is the file index.html, unchanged.

---

## Step 02: the function sends values

> In step 01 the page is always the same: the function only sends a file. Now the function sends **values** to the template.

**`main.py`** - replace the function `index`

```python
title = "Shopping list"
item = {"name": "notebook", "price": 1250}  # a dictionary, as in module 02


@app.get("/")
def index(request: Request):
    values = {"title": title, "item": item}
    return templates.TemplateResponse(request, "index.html", values)
```

- `title` and `item` are variables of the program: a text, and a dictionary.
- `values` is also a **dictionary**: the names that the template can use, and their values. It is the third argument of `TemplateResponse`.

<details class="file"><summary>The whole main.py</summary>

**`main.py`** - the whole file

```python
from pathlib import Path

import uvicorn
from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates

BASE_DIR = Path(__file__).parent  # the folder of this file

app = FastAPI()  # the application
templates = Jinja2Templates(directory=BASE_DIR / "templates")  # the templates of the pages

title = "Shopping list"
item = {"name": "notebook", "price": 1250}  # a dictionary, as in module 02


@app.get("/")
def index(request: Request):
    values = {"title": title, "item": item}
    return templates.TemplateResponse(request, "index.html", values)


@app.get("/about")
def about(request: Request):
    return templates.TemplateResponse(request, "about.html")


if __name__ == "__main__":
    uvicorn.run("main:app", port=8000, reload=True)
```

</details>

Note:
The page does not show the values yet: the template comes on the next slide.

---

## The template: places for the values

> The template of step 02 is the HTML of step 01, with places for the values that the function sends.

**`templates/index.html`** - the whole file. The new lines are brighter

```html [5,8-11]
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <title>{{ title }}</title>
</head>
<body>
    <h1>{{ title }}</h1>
    <p>The first thing to buy: {{ item.name }}, {{ item.price }} RSD.</p>
    <p>With VAT: {{ item.price * 1.2 }} RSD.</p>
    <p>On the receipt: {{ item.name | upper }}</p>
    <p><a href="/about">About this application</a></p>
</body>
</html>
```

- `{{ title }}` is replaced by the value sent under the name `title`: *Shopping list*.
- `{{ item.name }}` is the value of the dictionary `item` under the key `"name"`: *notebook*.

Note:
Everything outside of {{ }} is sent as it is written.
item.name is shorter than item["name"], which works in a template too.
The names in the dictionary of the function and in the template must be the same. A name that the function did not send is replaced by nothing, and no error is reported: check the spelling.

---

## Expressions and filters

> Between `{{` and `}}` we can also calculate a little, and change a value before it is shown.

<div class="columns"><div>

```html
<p>With VAT: {{ item.price * 1.2 }} RSD.</p>
<p>On the receipt: {{ item.name | upper }}</p>
```

- `item.price * 1.2` is an **expression**, calculated as in Python: `1500.0`.
- `| upper` is a **filter**: it changes the value on its left - here into capital letters. Others: `lower`, `length`, `round`.
- The values travel in **one direction**: from the Python code into the page.

</div><div>

![The page of step 02: the heading Shopping list, The first thing to buy: notebook, 1250 RSD. With VAT: 1500.0 RSD. On the receipt: NOTEBOOK](images/fastapi-values.png)

</div></div>

Note:
1250 * 1.2 is 1500.0, a float - the same calculation as the first example of the lecture on Python.
Keep the calculations in a template short; a longer one belongs into the Python code (step 03 calculates the total there).
A wrong name before a dot, a wrong filter or a mistake in an expression stops the page with the error 500: the terminal says UndefinedError, or "No filter named ...". A missing key after the dot shows nothing.

---

## One request, step by step

> Now we have all the parts. This happens every time the browser asks for a page - steps 3 and 4 are what we write.

![The path of one request: the browser sends GET /, Uvicorn and FastAPI find the function, our function prepares the values, our template is filled by Jinja2, and the HTML travels back](images/fastapi-request-cycle.svg)

Note:
Steps 3 and 4 are ours: a function in Python, and a template in HTML. The rest is done by the browser and by the tools.
The same steps are repeated for every page, and for every refresh of a page. Our function runs again each time.

---

<!-- .slide: class="exercise" -->
## Exercise 1: your first application

<div class="columns steps"><div>

1. Stop the program (Ctrl+C). Copy the folder `shopping-list`, and call the copy `my-site`. In all the exercises we work in `my-site`.
2. In `main.py` replace the lines of `title` and `item` with these - with your film and your name:

```python
title = "My site"
film = {"title": "Fargo", "year": 1996}
author = "Ana"
```

3. In `main.py`, `index` sends `title` and `film`. `about` sends `author`: it gets its own `values`, and its `TemplateResponse` the third argument.
4. `templates/index.html`: under the heading there is only the sentence *My favourite film: Fargo (1996)*, and the old link.
5. `templates/about.html`: *This site was made by Ana.*
6. Start it: `cd ../my-site`, then `python main.py`.

</div><div>

The result:

![The home page of my-site: the heading My site, the sentence My favourite film: Fargo (1996), and the link About this application](images/fastapi-exercise-1-index.png)

![The page About of my-site: This site was made by Ana.](images/fastapi-exercise-1-about.png)

</div></div>

<details><summary>Solution</summary>

**`main.py`** - replace `title`, `item` and the functions `index` and `about`

```python
title = "My site"
film = {"title": "Fargo", "year": 1996}
author = "Ana"


@app.get("/")
def index(request: Request):
    values = {"title": title, "film": film}
    return templates.TemplateResponse(request, "index.html", values)


@app.get("/about")
def about(request: Request):
    values = {"author": author}
    return templates.TemplateResponse(request, "about.html", values)
```

<div class="columns"><div>

**`templates/index.html`** - the whole file

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <title>{{ title }}</title>
</head>
<body>
    <h1>{{ title }}</h1>
    <p>My favourite film: {{ film.title }} ({{ film.year }})</p>
    <p><a href="/about">About this application</a></p>
</body>
</html>
```

</div><div>

**`templates/about.html`** - the whole file

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <title>About</title>
</head>
<body>
    <h1>About</h1>
    <p>This site was made by {{ author }}.</p>
    <p><a href="/">Back to the list</a></p>
</body>
</html>
```

</div></div>

</details>

Note:
About 15 minutes.
In VS Code: click on the folder shopping-list, Ctrl+C, then click on the empty place below it and Ctrl+V; then Rename.
Typical mistakes: a comma is missing between the pairs of a dictionary; the sentence shows nothing, because the name in the template and the name in the dictionary are different; the old application still runs on the port 8000, or the terminal is still in the folder shopping-list.

---

## Step 03: the list and its total, in Python

> Back to the shopping list: Ctrl+C, `cd ../shopping-list`, `python main.py`. Now it gets all its items.

**`main.py`** - replace `title`, `item` and the function `index`

```python
title = "Shopping list"
items = [  # a list of dictionaries, as in module 02
    {"name": "notebook", "price": 1250},
    {"name": "pen", "price": 120},
    {"name": "backpack", "price": 4500},
]


@app.get("/")
def index(request: Request):
    total = 0
    for item in items:
        total = total + item["price"]
    values = {"title": title, "items": items, "total": total}
    return templates.TemplateResponse(request, "index.html", values)
```

- The list and the loop are the same as in module 02. **Python calculates, the template shows.**

<details class="file"><summary>The whole main.py</summary>

**`main.py`** - the whole file

```python
from pathlib import Path

import uvicorn
from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates

BASE_DIR = Path(__file__).parent  # the folder of this file

app = FastAPI()  # the application
templates = Jinja2Templates(directory=BASE_DIR / "templates")  # the templates of the pages

title = "Shopping list"
items = [  # a list of dictionaries, as in module 02
    {"name": "notebook", "price": 1250},
    {"name": "pen", "price": 120},
    {"name": "backpack", "price": 4500},
]


@app.get("/")
def index(request: Request):
    total = 0
    for item in items:
        total = total + item["price"]
    values = {"title": title, "items": items, "total": total}
    return templates.TemplateResponse(request, "index.html", values)


@app.get("/about")
def about(request: Request):
    return templates.TemplateResponse(request, "about.html")


if __name__ == "__main__":
    uvicorn.run("main:app", port=8000, reload=True)
```

</details>

Note:
Until the template is changed on the next slide, the page shows Internal Server Error: the template still asks for the name of item, and the function does not send item any more.

---

## Repetition in a template: for

> The template does not know how many items there are. It repeats one piece of HTML for every item of the list.

<div class="columns wide"><div>

**`templates/index.html`** - the whole file

```html [9-15]
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <title>{{ title }}</title>
</head>
<body>
    <h1>{{ title }}</h1>
    <p>Things to buy: {{ items | length }}</p>
    <ul>
        {% for item in items %}
        <li>{{ item.name }}: {{ item.price }} RSD</li>
        {% endfor %}
    </ul>
    <p>Total: {{ total }} RSD</p>
    <p><a href="/about">About this application</a></p>
</body>
</html>
```

</div><div>

![The page of step 03: Things to buy: 3, the list with notebook, pen and backpack and their prices, and Total: 5870 RSD](images/fastapi-list-for.png)

- `{% ... %}` is a **statement**: it shows nothing, it controls the HTML.
- From `{% for %}` to `{% endfor %}`: repeated for every item.
- `| length`: how many items there are.

</div></div>

Note:
In each pass of the loop, item is the current element of the list.
A template does not know where the loop ends from the indentation, as Python does: that is why there is endfor.

---

## Step 04: decisions in a template: if

> Some items cost much more than others. The page marks every item of 1000 RSD or more.

<div class="columns wide"><div>

**`templates/index.html`** - replace the line `<li>...</li>`

```html
        <li>
            {{ item.name }}: {{ item.price }} RSD
            {% if item.price >= 1000 %}
            <strong>expensive</strong>
            {% endif %}
        </li>
```

- From `{% if ... %}` to `{% endif %}`: sent only when the condition holds.
- Conditions as in Python: `==`, `!=`, `<`, `>=`, `and`, `or`, `not`. There is also `{% else %}`.

<details class="file"><summary>The whole index.html</summary>

**`templates/index.html`** - the whole file

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <title>{{ title }}</title>
</head>
<body>
    <h1>{{ title }}</h1>
    <p>Things to buy: {{ items | length }}</p>
    <ul>
        {% for item in items %}
        <li>
            {{ item.name }}: {{ item.price }} RSD
            {% if item.price >= 1000 %}
            <strong>expensive</strong>
            {% endif %}
        </li>
        {% endfor %}
    </ul>
    <p>Total: {{ total }} RSD</p>
    <p><a href="/about">About this application</a></p>
</body>
</html>
```

</details>

</div><div>

![The page of step 04: notebook and backpack are marked expensive, pen is not](images/fastapi-list-if.png)

</div></div>

Note:
The decision is made on the server. The browser never sees the if: it receives the word expensive, or nothing. View page source shows it.

---

<!-- .slide: class="exercise" -->
## Exercise 2: a list of films

<div class="columns steps"><div>

In `my-site` (Ctrl+C, `cd ../my-site`, `python main.py`):

1. `main.py`: replace the line `film = ...` with this list:

```python
films = [
    {"title": "Fargo", "year": 1996},
    {"title": "Amélie", "year": 2001},
    {"title": "Heat", "year": 1995},
]
```

2. `main.py`: `index` sends `films` instead of `film`.
3. `templates/index.html`: instead of the sentence about the favourite film
   - the sentence *3 films* - the number comes from the filter `length`;
   - a list `<ul>`, with one `<li>` for every film: the title in capital letters (the filter `upper`), and the year in parentheses;
   - after a film made before 2000 the words *- a classic*.

</div><div>

The result:

![The page of my-site: 3 films, and the list FARGO (1996) - a classic, AMÉLIE (2001), HEAT (1995) - a classic](images/fastapi-exercise-2.png)

</div></div>

<details><summary>Solution</summary>

**`main.py`** - replace the line `film = ...`

```python
films = [
    {"title": "Fargo", "year": 1996},
    {"title": "Amélie", "year": 2001},
    {"title": "Heat", "year": 1995},
]
```

**`main.py`** - replace the function `index`

```python
@app.get("/")
def index(request: Request):
    values = {"title": title, "films": films}
    return templates.TemplateResponse(request, "index.html", values)
```

**`templates/index.html`** - the whole file

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <title>{{ title }}</title>
</head>
<body>
    <h1>{{ title }}</h1>
    <p>{{ films | length }} films</p>
    <ul>
        {% for film in films %}
        <li>
            {{ film.title | upper }} ({{ film.year }})
            {% if film.year < 2000 %}
            - a classic
            {% endif %}
        </li>
        {% endfor %}
    </ul>
    <p><a href="/about">About this application</a></p>
</body>
</html>
```

</details>

Note:
About 10 minutes.
To see an empty list, write films = [] for a moment.

---

## Step 05: a frame for all the pages

> Every page repeats the same head and the same links. What all the pages share is written once: in a **layout**.

**`templates/layout.html`** - the whole file

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <title>{% block title %}Shopping list{% endblock %}</title>
    <link rel="stylesheet" href="/static/site.css">
</head>
<body>
    {% include "menu.html" %}
    {% block content %}{% endblock %}
    <footer>Developing Software Solutions</footer>
</body>
</html>
```

- `{% block title %}` and `{% block content %}` are places that every page fills.
- The text in a block of the layout, here *Shopping list*, is used when a page does not fill it.

Note:
This slide and the next five belong together: the pages get their look only after the last of them.
index.html and about.html of step 04 repeat the head of the page and the links; every new page would repeat them again, and a change would have to be made in every file.

---

## A piece in its own file: include

> The menu is a piece of the layout with a job of its own. It is easier to find, and to change, in a file of its own.

**`templates/menu.html`** - the whole file

```html
<nav>
    <a href="/">Shopping list</a>
    <a href="/about">About</a>
</nav>
```

- The layout puts it in its place with `{% include "menu.html" %}`: the text of the file is inserted there, as it is.
- A new page of the application gets its link here - in one file, for all the pages.

---

## A page fills the blocks

> With the layout, a page contains only what is special for it.

<div class="columns"><div>

**`templates/index.html`** - the whole file

```html
{% extends "layout.html" %}

{% block content %}
<h1>{{ title }}</h1>
<p>Things to buy: {{ items | length }}</p>
<ul>
    {% for item in items %}
    <li>
        {{ item.name }}: {{ item.price }} RSD
        {% if item.price >= 1000 %}
        <strong>expensive</strong>
        {% endif %}
    </li>
    {% endfor %}
</ul>
<p>Total: {{ total }} RSD</p>
{% endblock %}
```

</div><div>

**`templates/about.html`** - the whole file

```html
{% extends "layout.html" %}

{% block title %}About{% endblock %}

{% block content %}
<h1>About</h1>
<p>A small web application, made in the DSS course.</p>
{% endblock %}
```

- `{% extends "layout.html" %}`: this page is the layout, with its blocks filled.
- `index.html` does not fill the block `title`, so its title is *Shopping list*, from the layout.

</div></div>

Note:
Everything outside of the blocks is left out: the head, the menu and the footer come from the layout.

---

## The layout and the page together

> For every request, Jinja2 puts the layout and the page together again: the browser always gets one complete page.

![The layout gives the frame: the place for the title, the menu, the place for the content, and the footer. The page about.html fills the two blocks. The browser receives one complete page: the title About, the menu, the content and the footer.](images/jinja-layout-blocks.svg)

Note:
The browser never sees the blocks: they are filled on the server.

---

<!-- .slide: class="listing" -->
## The look: a style sheet

> The layout links `/static/site.css`: the file `site.css` in the folder `static`, next to `templates`.

<div class="columns"><div>

**`static/site.css`** - the whole file

```css
body {
    max-width: 640px;
    margin: 0 auto;
    padding: 0 16px;
    font-family: Arial, sans-serif;
}
nav {
    padding: 14px 0;
    border-bottom: 3px solid #9b1c31;
}
nav a {
    margin-right: 18px;
    font-weight: bold;
}
a, strong {
    color: #9b1c31;
}
footer {
    margin-top: 32px;
    border-top: 1px solid #ccc;
    color: #777;
}
```

</div><div>

The page with this style - after the change of `main.py` on the next slide:

![The page of step 05: the menu Shopping list and About, the list with the expensive items in red, the total, and the footer](images/fastapi-layout.png)

</div></div>

Note:
The rules are the ones of the lecture on CSS: the width of the page, the menu, the colour of strong (the word expensive), and the footer.
Bootstrap can be linked from a CDN in the layout, as in module 01: module 04 does so.

---

## Static files: the folder `static`

> A style sheet is not a template: it is sent as it is. The application has to know in which folder such files are.

**`main.py`** - replace the beginning, above `title = ...`

```python [5,12]
from pathlib import Path

import uvicorn
from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

BASE_DIR = Path(__file__).parent  # the folder of this file

app = FastAPI()  # the application
templates = Jinja2Templates(directory=BASE_DIR / "templates")  # the templates of the pages
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"))  # the style sheet
```

- The last line says: an address that starts with `/static` is answered with a file of the folder `static`. So `/static/site.css` is the file `static/site.css`.

<details class="file"><summary>The whole main.py</summary>

**`main.py`** - the whole file

```python
from pathlib import Path

import uvicorn
from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

BASE_DIR = Path(__file__).parent  # the folder of this file

app = FastAPI()  # the application
templates = Jinja2Templates(directory=BASE_DIR / "templates")  # the templates of the pages
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"))  # the style sheet

title = "Shopping list"
items = [  # a list of dictionaries, as in module 02
    {"name": "notebook", "price": 1250},
    {"name": "pen", "price": 120},
    {"name": "backpack", "price": 4500},
]


@app.get("/")
def index(request: Request):
    total = 0
    for item in items:
        total = total + item["price"]
    values = {"title": title, "items": items, "total": total}
    return templates.TemplateResponse(request, "index.html", values)


@app.get("/about")
def about(request: Request):
    return templates.TemplateResponse(request, "about.html")


if __name__ == "__main__":
    uvicorn.run("main:app", port=8000, reload=True)
```

</details>

Note:
The folder static has to exist before the program is started: otherwise it stops with the error "Directory ... does not exist".
Static files - style sheets, pictures - are sent unchanged, like the pages of the first part of the course.
Demonstration: change something in layout.html, save it, and refresh: all the pages change. A changed style is sometimes shown only after Ctrl+F5, because the browser keeps the old file.

---

<!-- .slide: class="exercise" -->
## Exercise 3: a layout for your site

<div class="columns steps"><div>

1. Copy from `shopping-list` into `my-site`: the folder `static`, and the files `layout.html` and `menu.html` of the folder `templates`.
2. `main.py`: the beginning, above `title = ...`, becomes the same as in step 05 (the previous slide).
3. `layout.html`: the title is *My site*, and the footer *Made by Ana* - with your name.
4. `menu.html`: the links are *Films* (`/`) and *About* (`/about`).
5. `index.html` and `about.html` extend the layout, as the pages of step 05. The heading and the text go into the block `content`; the page About fills also the block `title`, with *About*. The old links at the bottom are deleted: the menu has them.
6. `site.css`: another colour. Replace `#9b1c31` with `#1b5e9b` - it stands there twice.

</div><div>

The result:

![The home page of my-site with a blue menu Films and About, the list of the films, and the footer Made by Ana](images/fastapi-exercise-3.png)

The page *About* has the same menu and the same footer.

</div></div>

<details><summary>Solution</summary>

<div class="columns"><div>

**`templates/layout.html`** - the whole file

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <title>{% block title %}My site{% endblock %}</title>
    <link rel="stylesheet" href="/static/site.css">
</head>
<body>
    {% include "menu.html" %}
    {% block content %}{% endblock %}
    <footer>Made by Ana</footer>
</body>
</html>
```

**`templates/menu.html`** - the whole file

```html
<nav>
    <a href="/">Films</a>
    <a href="/about">About</a>
</nav>
```

**`templates/about.html`** - the whole file

```html
{% extends "layout.html" %}

{% block title %}About{% endblock %}

{% block content %}
<h1>About</h1>
<p>This site was made by {{ author }}.</p>
{% endblock %}
```

</div><div>

**`templates/index.html`** - the whole file

```html
{% extends "layout.html" %}

{% block content %}
<h1>{{ title }}</h1>
<p>{{ films | length }} films</p>
<ul>
    {% for film in films %}
    <li>
        {{ film.title | upper }} ({{ film.year }})
        {% if film.year < 2000 %}
        - a classic
        {% endif %}
    </li>
    {% endfor %}
</ul>
{% endblock %}
```

**`static/site.css`** - the whole file

```css
body {
    max-width: 640px;
    margin: 0 auto;
    padding: 0 16px;
    font-family: Arial, sans-serif;
}
nav {
    padding: 14px 0;
    border-bottom: 3px solid #1b5e9b;
}
nav a {
    margin-right: 18px;
    font-weight: bold;
}
a, strong {
    color: #1b5e9b;
}
footer {
    margin-top: 32px;
    border-top: 1px solid #ccc;
    color: #777;
}
```

</div></div>

**`main.py`** - replace the beginning, above `title = ...`

```python
from pathlib import Path

import uvicorn
from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

BASE_DIR = Path(__file__).parent  # the folder of this file

app = FastAPI()  # the application
templates = Jinja2Templates(directory=BASE_DIR / "templates")  # the templates of the pages
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"))  # the style sheet
```

</details>

Note:
About 15 minutes.
In my-site the program is started again after the copying: Ctrl+C, cd ../my-site, python main.py.
Replacing everywhere in a file, in VS Code: Ctrl+H.

---

## Getting values from the user

> Until now every value came from our Python code. Now the user sends values - but a page has no connection with our variables.

- When the user types into a field, nothing happens on the server. The value comes in the **next request**: when the user clicks a button of a form, or a link.

| The value travels in | Example of a request | The function receives it as | Step |
|---|---|---|---|
| the address (a `GET` form) | `GET /?budget=6000` | `budget: str = ""` | 06 |
| the path (a link) | `GET /items/2` | `number: str` | 07 |
| the body of the request (a `POST` form) | `POST /items/add` with `name=milk&price=150` | `name: str = Form("")` | 08 |

- In all three cases the value arrives as a **parameter** of our function, and it is always a **text** - like the answer of `input()` in module 02.

Note:
The names in a form (the attribute name of every field) and the pairs name=value were explained in the lecture on HTML.
There is no automatic connection between a field of the page and a variable of the program. Every value makes a round trip: variable, template, page, request, parameter.

---

## Step 06: a GET form - the budget

> *Is my budget enough for the list?* A question that changes nothing is sent with `GET`: its values travel in the address.

Back to the shopping list: Ctrl+C, `cd ../shopping-list`, `python main.py`.

**`templates/index.html`** - add above the last line, `{% endblock %}`

```html
<form method="get" action="/">
    My budget: <input name="budget" value="{{ budget }}" size="6"> RSD
    <button>Check</button>
</form>
<p>{{ message }}</p>
```

- The button sends the form to the address of `action`, with the field in it: `/?budget=6000`.
- `value="{{ budget }}"`: the field shows the budget that was sent, so the user does not have to type it again.

<details class="file"><summary>The whole index.html</summary>

**`templates/index.html`** - the whole file

```html
{% extends "layout.html" %}

{% block content %}
<h1>{{ title }}</h1>
<p>Things to buy: {{ items | length }}</p>
<ul>
    {% for item in items %}
    <li>
        {{ item.name }}: {{ item.price }} RSD
        {% if item.price >= 1000 %}
        <strong>expensive</strong>
        {% endif %}
    </li>
    {% endfor %}
</ul>
<p>Total: {{ total }} RSD</p>

<form method="get" action="/">
    My budget: <input name="budget" value="{{ budget }}" size="6"> RSD
    <button>Check</button>
</form>
<p>{{ message }}</p>
{% endblock %}
```

</details>

Note:
The form works after the next two slides. Until then the button already changes the address: /?budget=6000.

---

## The text becomes a number

> The budget arrives as a text. To calculate with it, we turn it into a number - as in module 02.

**`main.py`** - add above the function `index`

```python
def to_number(text):
    """Turns a text into a whole number. A text that is not a number gives -1."""
    try:
        return int(text)
    except ValueError:
        return -1
```

<div class="columns"><div>

| `text` | `to_number(text)` |
|---|---|
| `"6000"` | `6000` |
| `"abc"` | `-1` |
| `""` | `-1` |

</div><div>

- `int("abc")` gives a `ValueError`. `except` catches it, and our function returns `-1`.
- A budget, a price and a position are never negative. So `-1`, or any other negative number, means for us: *this is not a good value*.

</div></div>

Note:
The text "12.5" also gives -1: it is not a whole number.
The sample with try and except in module 02 is 10_errors.py. FastAPI can convert and check values by itself, but we write it ourselves: it is ordinary Python, and we choose the message for the user.

---

<!-- .slide: class="listing" -->
## The function checks, and calculates

> The parameter `budget` gets the value of the field with the same name. If nothing was sent, it is the empty text.

**`main.py`** - replace the function `index`

```python
@app.get("/")
def index(request: Request, budget: str = ""):
    total = 0
    for item in items:
        total = total + item["price"]

    message = ""
    if budget != "":
        number = to_number(budget)
        if number < 0:
            message = "The budget must be a whole number."
        elif number >= total:
            message = f"The budget is enough: {number - total} RSD remain."
        else:
            message = f"The budget is too small: {total - number} RSD are missing."

    values = {"title": title, "items": items, "total": total, "budget": budget, "message": message}
    return templates.TemplateResponse(request, "index.html", values)
```

<details class="file"><summary>The whole main.py</summary>

**`main.py`** - the whole file

```python
from pathlib import Path

import uvicorn
from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

BASE_DIR = Path(__file__).parent  # the folder of this file

app = FastAPI()  # the application
templates = Jinja2Templates(directory=BASE_DIR / "templates")  # the templates of the pages
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"))  # the style sheet

title = "Shopping list"
items = [  # a list of dictionaries, as in module 02
    {"name": "notebook", "price": 1250},
    {"name": "pen", "price": 120},
    {"name": "backpack", "price": 4500},
]


def to_number(text):
    """Turns a text into a whole number. A text that is not a number gives -1."""
    try:
        return int(text)
    except ValueError:
        return -1


@app.get("/")
def index(request: Request, budget: str = ""):
    total = 0
    for item in items:
        total = total + item["price"]

    message = ""
    if budget != "":
        number = to_number(budget)
        if number < 0:
            message = "The budget must be a whole number."
        elif number >= total:
            message = f"The budget is enough: {number - total} RSD remain."
        else:
            message = f"The budget is too small: {total - number} RSD are missing."

    values = {"title": title, "items": items, "total": total, "budget": budget, "message": message}
    return templates.TemplateResponse(request, "index.html", values)


@app.get("/about")
def about(request: Request):
    return templates.TemplateResponse(request, "about.html")


if __name__ == "__main__":
    uvicorn.run("main:app", port=8000, reload=True)
```

</details>

Note:
First the check, then the calculation: an ordinary if - elif - else. The answer for the user is a text, message, that the template shows under the form.
When the page is opened without a budget, message stays empty, and the paragraph shows nothing.

---

## The answer to a GET form

> The button asks for a new page, with the value of the field in the address.

<div class="columns"><div>

![The page of step 06 after the budget 6000 was sent: the address localhost:8000/?budget=6000, the field shows 6000, and the sentence The budget is enough: 130 RSD remain.](images/fastapi-budget-get.png)

</div><div>

![The page of step 06 after the budget abc was sent: the sentence The budget must be a whole number.](images/fastapi-budget-abc.png)

</div></div>

- After the `?` in the address come the fields of the form, as `name=value`.
- `abc` is not a number: our `if` answers with a message, and the program works on.
- Nothing is changed on the server. The address can be saved, or sent to somebody.

Note:
6000 - 5870 = 130.
Demonstration: change the number in the address bar by hand, and press Enter: the same page, for another budget. A link can carry values in the same way: <a href="/?budget=10000">.
If there are more fields, the pairs are separated by &: /?budget=6000&currency=RSD

---

<!-- .slide: class="exercise" -->
## Exercise 4: from euros to dinars

<div class="columns steps"><div>

In `my-site` (Ctrl+C, `cd ../my-site`, `python main.py`):

1. `main.py`: copy the function `to_number` from the shopping list, above `index`.
2. `main.py`: add this below `index`, and write the two messages (1 euro is 117 dinars):

```python
@app.get("/converter")
def converter(request: Request, amount: str = ""):
    message = ""
    if amount != "":
        number = to_number(amount)
        if number < 0:
            message = ...
        else:
            message = ...
    values = {"amount": amount, "message": message}
    return templates.TemplateResponse(request, "converter.html", values)
```

3. `templates/converter.html`, a new page that extends the layout: the title *Converter*, the heading *Euros to dinars*, a `GET` form (action `/converter`, the field `amount`, the button *Convert*), and a paragraph with `message`.
4. `menu.html`: the link *Converter*, to `/converter`.

</div><div>

The result, for `50` and for `abc`:

![The page Converter: the field shows 50, and below it stands 50 EUR is 5850 RSD.](images/fastapi-exercise-4-number.png)

![The page Converter: the field shows abc, and below it stands Type a whole number.](images/fastapi-exercise-4-text.png)

</div></div>

<details><summary>Solution</summary>

**`main.py`** - add above the function `index`

```python
def to_number(text):
    """Turns a text into a whole number. A text that is not a number gives -1."""
    try:
        return int(text)
    except ValueError:
        return -1
```

**`main.py`** - add below the function `index`

```python
@app.get("/converter")
def converter(request: Request, amount: str = ""):
    message = ""
    if amount != "":
        number = to_number(amount)
        if number < 0:
            message = "Type a whole number."
        else:
            message = f"{number} EUR is {number * 117} RSD."
    values = {"amount": amount, "message": message}
    return templates.TemplateResponse(request, "converter.html", values)
```

<div class="columns"><div>

**`templates/converter.html`** - the whole file

```html
{% extends "layout.html" %}

{% block title %}Converter{% endblock %}

{% block content %}
<h1>Euros to dinars</h1>
<form method="get" action="/converter">
    Euros: <input name="amount" value="{{ amount }}" size="6">
    <button>Convert</button>
</form>
<p>{{ message }}</p>
{% endblock %}
```

</div><div>

**`templates/menu.html`** - the whole file

```html
<nav>
    <a href="/">Films</a>
    <a href="/converter">Converter</a>
    <a href="/about">About</a>
</nav>
```

</div></div>

</details>

Note:
About 15 minutes.
The address /converter is the address of the page and also the action of its form: the same function answers both.

---

## Step 07: a page for every item

> Every item gets a page of its own, with an address of its own: `/items/0`, `/items/1`, `/items/2` ...

**`main.py`** - add below the function `index`

```python
@app.get("/items/{number}")
def item_detail(request: Request, number: str):
    position = to_number(number)
    if position < 0 or position >= len(items):
        values = {"message": "There is no such item."}
        return templates.TemplateResponse(request, "error.html", values)
    item = items[position]
    values = {"item": item, "with_vat": round(item["price"] * 1.2, 2)}
    return templates.TemplateResponse(request, "item_detail.html", values)
```

- `{number}` in the route is a place for a value: from `/items/2`, the parameter `number` gets the text `"2"`.
- The number is the position of the item in the list, counted from 0. First we check it: `abc` and `9` lead to the page `error.html`.

<details class="file"><summary>The whole main.py</summary>

**`main.py`** - the whole file

```python
from pathlib import Path

import uvicorn
from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

BASE_DIR = Path(__file__).parent  # the folder of this file

app = FastAPI()  # the application
templates = Jinja2Templates(directory=BASE_DIR / "templates")  # the templates of the pages
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"))  # the style sheet

title = "Shopping list"
items = [  # a list of dictionaries, as in module 02
    {"name": "notebook", "price": 1250},
    {"name": "pen", "price": 120},
    {"name": "backpack", "price": 4500},
]


def to_number(text):
    """Turns a text into a whole number. A text that is not a number gives -1."""
    try:
        return int(text)
    except ValueError:
        return -1


@app.get("/")
def index(request: Request, budget: str = ""):
    total = 0
    for item in items:
        total = total + item["price"]

    message = ""
    if budget != "":
        number = to_number(budget)
        if number < 0:
            message = "The budget must be a whole number."
        elif number >= total:
            message = f"The budget is enough: {number - total} RSD remain."
        else:
            message = f"The budget is too small: {total - number} RSD are missing."

    values = {"title": title, "items": items, "total": total, "budget": budget, "message": message}
    return templates.TemplateResponse(request, "index.html", values)


@app.get("/items/{number}")
def item_detail(request: Request, number: str):
    position = to_number(number)
    if position < 0 or position >= len(items):
        values = {"message": "There is no such item."}
        return templates.TemplateResponse(request, "error.html", values)
    item = items[position]
    values = {"item": item, "with_vat": round(item["price"] * 1.2, 2)}
    return templates.TemplateResponse(request, "item_detail.html", values)


@app.get("/about")
def about(request: Request):
    return templates.TemplateResponse(request, "about.html")


if __name__ == "__main__":
    uvicorn.run("main:app", port=8000, reload=True)
```

</details>

Note:
Back to the shopping list: Ctrl+C, cd ../shopping-list, python main.py.
return ends the function: the lines below the if are executed only for a good number.
The price with VAT is calculated and rounded in Python: in the template, a price like 333 * 1.2 would show as 399.59999999999997.
A real application would also send the status 404 with the page of the error: TemplateResponse(request, "error.html", {...}, status_code=404).

---

<!-- .slide: class="listing" -->
## The two new pages

> The page of an item, and a page for all the errors. Both extend the layout, like the other pages.

<div class="columns"><div>

**`templates/item_detail.html`** - the whole file

```html
{% extends "layout.html" %}

{% block title %}{{ item.name }}{% endblock %}

{% block content %}
<h1>{{ item.name | upper }}</h1>
<p>Price: {{ item.price }} RSD, with VAT {{ with_vat }} RSD.</p>
<p><a href="/">Back to the list</a></p>
{% endblock %}
```

![The page of the item number 2 at localhost:8000/items/2: the heading BACKPACK, Price: 4500 RSD, with VAT 5400.0 RSD, and the link Back to the list](images/fastapi-item-path.png)

</div><div>

**`templates/error.html`** - the whole file

```html
{% extends "layout.html" %}

{% block title %}Error{% endblock %}

{% block content %}
<h1>That did not work</h1>
<p>{{ message }}</p>
<p><a href="/">Back to the list</a></p>
{% endblock %}
```

![The page of the address localhost:8000/items/9: the heading That did not work, and the sentence There is no such item.](images/fastapi-item-error.png)

</div></div>

Note:
Try the addresses /items/2, /items/9 and /items/abc.
The page error.html only shows the message that the function sends: every function can use it.

---

## A link for every item

> The user does not type addresses. The list leads to the pages of the items.

**`templates/index.html`** - replace the line `{{ item.name }}: {{ item.price }} RSD`

```html
        <a href="/items/{{ loop.index0 }}">{{ item.name }}</a>: {{ item.price }} RSD
```

<div class="columns"><div>

- Inside a loop, `loop.index0` is the number of the pass, counted from 0: the position of the item in the list.
- The template makes three links: `/items/0`, `/items/1` and `/items/2`.

<details class="file"><summary>The whole index.html</summary>

**`templates/index.html`** - the whole file

```html
{% extends "layout.html" %}

{% block content %}
<h1>{{ title }}</h1>
<p>Things to buy: {{ items | length }}</p>
<ul>
    {% for item in items %}
    <li>
        <a href="/items/{{ loop.index0 }}">{{ item.name }}</a>: {{ item.price }} RSD
        {% if item.price >= 1000 %}
        <strong>expensive</strong>
        {% endif %}
    </li>
    {% endfor %}
</ul>
<p>Total: {{ total }} RSD</p>

<form method="get" action="/">
    My budget: <input name="budget" value="{{ budget }}" size="6"> RSD
    <button>Check</button>
</form>
<p>{{ message }}</p>
{% endblock %}
```

</details>

</div><div>

![The page of step 07: notebook, pen and backpack are links now](images/fastapi-item-links.png)

</div></div>

Note:
View page source shows the three addresses.
loop.index counts from 1.

---

<!-- .slide: class="exercise" -->
## Exercise 5: a page for every film

<div class="columns steps"><div>

In `my-site` (Ctrl+C, `cd ../my-site`, `python main.py`):

1. Copy `templates/error.html` from `shopping-list`. It needs no change.
2. `main.py`: the function `film_detail` for the route `/films/{number}`. Copy `item_detail` below `index`, and change it: the list is `films`, the page `film_detail.html` gets only `film`, and the message is *There is no such film.*
3. `templates/film_detail.html`, a new page: the title and the heading are the title of the film. Below them are *Year: 1996* and the link *Back to the list*.
4. `templates/index.html`: the title of every film becomes a link to its page, with `loop.index0`.

Try also the addresses `/films/9` and `/films/abc`.

</div><div>

The result, for `/films/0` and `/films/9`:

![The page localhost:8000/films/0: the heading Fargo, Year: 1996, and the link Back to the list](images/fastapi-exercise-5-film.png)

![The page localhost:8000/films/9: That did not work. There is no such film.](images/fastapi-exercise-5-error.png)

</div></div>

<details><summary>Solution</summary>

**`main.py`** - add below the function `index`

```python
@app.get("/films/{number}")
def film_detail(request: Request, number: str):
    position = to_number(number)
    if position < 0 or position >= len(films):
        values = {"message": "There is no such film."}
        return templates.TemplateResponse(request, "error.html", values)
    values = {"film": films[position]}
    return templates.TemplateResponse(request, "film_detail.html", values)
```

**`templates/film_detail.html`** - the whole file

```html
{% extends "layout.html" %}

{% block title %}{{ film.title }}{% endblock %}

{% block content %}
<h1>{{ film.title }}</h1>
<p>Year: {{ film.year }}</p>
<p><a href="/">Back to the list</a></p>
{% endblock %}
```

**`templates/index.html`** - replace the line `{{ film.title | upper }} ({{ film.year }})`

```html
        <a href="/films/{{ loop.index0 }}">{{ film.title | upper }}</a> ({{ film.year }})
```

</details>

Note:
About 15 minutes.

---

## Step 08: a POST form - a new item

> Adding an item **changes** something on the server. Such a request is sent with `POST`.

Back to the shopping list: Ctrl+C, `cd ../shopping-list`, `python main.py`.

**`templates/index.html`** - add above the last line, `{% endblock %}`

```html
<h2>A new item</h2>
<form method="post" action="/items/add">
    Name: <input name="name" size="12">
    Price: <input name="price" size="6"> RSD
    <button>Add</button>
</form>
<br>
<form method="post" action="/items/clear">
    <button>Clear the list</button>
</form>
```

- There are two forms. Each of them sends its request to its own address, the one in `action`.
- The values of a `POST` travel in the body of the request, not in the address.

<details class="file"><summary>The whole index.html</summary>

**`templates/index.html`** - the whole file

```html
{% extends "layout.html" %}

{% block content %}
<h1>{{ title }}</h1>
<p>Things to buy: {{ items | length }}</p>
<ul>
    {% for item in items %}
    <li>
        <a href="/items/{{ loop.index0 }}">{{ item.name }}</a>: {{ item.price }} RSD
        {% if item.price >= 1000 %}
        <strong>expensive</strong>
        {% endif %}
    </li>
    {% endfor %}
</ul>
<p>Total: {{ total }} RSD</p>

<form method="get" action="/">
    My budget: <input name="budget" value="{{ budget }}" size="6"> RSD
    <button>Check</button>
</form>
<p>{{ message }}</p>

<h2>A new item</h2>
<form method="post" action="/items/add">
    Name: <input name="name" size="12">
    Price: <input name="price" size="6"> RSD
    <button>Add</button>
</form>
<br>
<form method="post" action="/items/clear">
    <button>Clear the list</button>
</form>
{% endblock %}
```

</details>

Note:
The buttons work after the next slides. Now they show {"detail":"Method Not Allowed"}: the address /items/add fits the route /items/{number}, but that one answers only a GET.

---

## Where is the list? A global variable

> The new item has to stay in the list after the function ends. A local variable would disappear: we need a **global** one.

```python
items = [  # a list of dictionaries, as in module 02
    {"name": "notebook", "price": 1250},
    {"name": "pen", "price": 120},
    {"name": "backpack", "price": 4500},
]
```

- This is in our `main.py` since step 03: `items` is written outside of all the functions, so it is a **global variable**. It lives as long as the program runs, and all the functions see it.
- A function that changes a global variable says so in its first line: `global items` - as in module 02.
- What an application remembers between two requests is its **state**. Here it is the list `items`.

Note:
HTTP is stateless: the server does not remember the previous request by itself, only our variables do.
The sample of module 02 is 12_global.py. items.append(...) alone would work without global, because it does not give the variable a new value; items = [] would not. We write global in both functions: so it is clear that the function changes the list.

---

## The function that adds an item

**`main.py`** - replace the line `from fastapi import FastAPI, Request`

```python
from fastapi import FastAPI, Form, Request
from fastapi.responses import RedirectResponse
```

**`main.py`** - add below the function `item_detail`

```python
@app.post("/items/add")
def add_item(request: Request, name: str = Form(""), price: str = Form("")):
    global items
    number = to_number(price)
    if name == "" or number < 0:
        values = {"message": "Type a name, and a price that is a whole number."}
        return templates.TemplateResponse(request, "error.html", values)
    items.append({"name": name, "price": number})
    return RedirectResponse("/", status_code=303)
```

- `@app.post(...)` is the route of a `POST` request.
- First the check: a name, and a price that is a whole number. Then the new item, a dictionary, is added to the list.

Note:
If the check does not succeed, the page of the error is shown, and the list is not changed.
The parameters with Form are explained on the next slide, and the last line of the function on the one after it.

---

## The values of the form: `Form("")`

> How do the values get from the form into the function? By their names: a field `price` goes to the parameter `price`.

| The field in `index.html` | The parameter of `add_item` | The user has typed | The function gets |
|---|---|---|---|
| `<input name="name">` | `name: str = Form("")` | milk | `"milk"` |
| `<input name="price">` | `price: str = Form("")` | 150 | `"150"` - a text |

- `Form(...)` says **where** the value is: in the form that has arrived with the `POST` request.
- `""` is the value if there is no such field in the request: the empty text.
- Without `Form`, FastAPI looks for the value in the address. So this is the same idea as in step 06:

```python
def index(request: Request, budget: str = ""):                                 # GET: from the address
def add_item(request: Request, name: str = Form(""), price: str = Form("")):   # POST: from the form
```

Note:
A typical mistake: the field has no attribute name, or the names are different (name="cost", and the parameter price). Then the function gets the empty text, and the page says: Type a name, and a price that is a whole number.
Form is imported from fastapi: from fastapi import FastAPI, Form, Request.

---

## Post/Redirect/Get

> After a `POST`, the function sends no page: it sends the browser **back to the page**, which it asks for with a `GET`.

![A POST is answered with 303 See Other, and then the browser asks for the page with a GET](images/fastapi-post-redirect-get.svg)

```python
    return RedirectResponse("/", status_code=303)
```

- Every function that changes something ends so. F5 then repeats only the harmless `GET`.

Note:
Refreshing the page (F5) repeats the last request: with this line it is the GET of the page, never the change.
303 is the status See Other: ask for this address with a GET. The number has to be given: without it RedirectResponse answers 307, and then the browser repeats the POST at the new address.
If the POST function returned the page itself, a refresh would send the form again (the browser asks first), and the item would be added once more.
A second advantage: the page is built in one place only, in the function index.

---

## The function that clears the list

**`main.py`** - add below the function `add_item`

```python
@app.post("/items/clear")
def clear_items():
    global items
    items = []
    return RedirectResponse("/", status_code=303)
```

- `items = []` gives the global variable a new value: an empty list. Without `global items`, Python would make a new local variable, and the list would stay as it was.
- The list is **shared by all the users**: open the page in another browser, and it shows the same list.
- The list is **reset when the program restarts**: save `main.py`, and the three items are there again. In module 05 we will keep them in a database.

<details class="file"><summary>The whole main.py</summary>

**`main.py`** - the whole file

```python
from pathlib import Path

import uvicorn
from fastapi import FastAPI, Form, Request
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

BASE_DIR = Path(__file__).parent  # the folder of this file

app = FastAPI()  # the application
templates = Jinja2Templates(directory=BASE_DIR / "templates")  # the templates of the pages
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"))  # the style sheet

title = "Shopping list"
items = [  # a list of dictionaries, as in module 02
    {"name": "notebook", "price": 1250},
    {"name": "pen", "price": 120},
    {"name": "backpack", "price": 4500},
]


def to_number(text):
    """Turns a text into a whole number. A text that is not a number gives -1."""
    try:
        return int(text)
    except ValueError:
        return -1


@app.get("/")
def index(request: Request, budget: str = ""):
    total = 0
    for item in items:
        total = total + item["price"]

    message = ""
    if budget != "":
        number = to_number(budget)
        if number < 0:
            message = "The budget must be a whole number."
        elif number >= total:
            message = f"The budget is enough: {number - total} RSD remain."
        else:
            message = f"The budget is too small: {total - number} RSD are missing."

    values = {"title": title, "items": items, "total": total, "budget": budget, "message": message}
    return templates.TemplateResponse(request, "index.html", values)


@app.get("/items/{number}")
def item_detail(request: Request, number: str):
    position = to_number(number)
    if position < 0 or position >= len(items):
        values = {"message": "There is no such item."}
        return templates.TemplateResponse(request, "error.html", values)
    item = items[position]
    values = {"item": item, "with_vat": round(item["price"] * 1.2, 2)}
    return templates.TemplateResponse(request, "item_detail.html", values)


@app.post("/items/add")
def add_item(request: Request, name: str = Form(""), price: str = Form("")):
    global items
    number = to_number(price)
    if name == "" or number < 0:
        values = {"message": "Type a name, and a price that is a whole number."}
        return templates.TemplateResponse(request, "error.html", values)
    items.append({"name": name, "price": number})
    return RedirectResponse("/", status_code=303)


@app.post("/items/clear")
def clear_items():
    global items
    items = []
    return RedirectResponse("/", status_code=303)


@app.get("/about")
def about(request: Request):
    return templates.TemplateResponse(request, "about.html")


if __name__ == "__main__":
    uvicorn.run("main:app", port=8000, reload=True)
```

</details>

Note:
Demonstration: add an item, press F5 (it is not added again), open the page in another browser, then add an empty line to main.py and save it.

---

## The whole application

> A button cannot call a Python function. It sends a request to an address - and the route of that address leads to the function.

| The user | The request | The function |
|---|---|---|
| opens the page | `GET /` | `index` |
| types a budget, and presses *Check* | `GET /?budget=6000` | `index`, with `budget` |
| clicks on an item | `GET /items/2` | `item_detail`, with `number` |
| presses *Add* | `POST /items/add` with `name=milk&price=150` | `add_item`, with `name` and `price` |
| presses *Clear the list* | `POST /items/clear` | `clear_items` |
| clicks on *About* | `GET /about` | `about` |

- Every web application is a list of such rows: a method and an address, and the function that answers.

Note:
This table is a good plan for a new application: first the rows, then the functions and the templates.

---

## GET or POST?

> Two kinds of requests, for two kinds of jobs.

| | `GET` | `POST` |
|---|---|---|
| The values travel | in the address: `/?budget=6000` | in the body of the request |
| We use it for | **asking**: a calculation, a search, a page | **changing**: adding, deleting, saving |
| Sending the same request again | is harmless | repeats the change |
| The address of the result | can be saved, or sent to somebody | cannot |
| In the shopping list | `/`, `/?budget=6000`, `/items/2` | `/items/add`, `/items/clear` |

- A link, and an address typed by hand, always send a `GET`. The rule: a `GET` request must not change the data of the application.

Note:
An HTML form knows only GET and POST. That is why clearing the list is a POST to an address that ends with /clear, and deleting an actor in module 04 a POST to an address that ends with /delete.

---

## When something goes wrong

> Mistakes are normal while an application is written. The browser and the terminal say where to look.

| The browser shows | The usual cause |
|---|---|
| `{"detail":"Not Found"}` | a mistake in the address: there is no such route |
| `{"detail":"Method Not Allowed"}` | the form sends a `POST`, and the route is `@app.get` - or the other way round |
| `Internal Server Error` | an error in our program: the details are in the **terminal** |
| the page cannot be reached | the program does not run: the terminal shows why |

For example, if the name of a template is written wrong in the function `item_detail`, the terminal ends with:

```text
  File ".../shopping-list/main.py", line 59, in item_detail
    return templates.TemplateResponse(request, "item_detial.html", values)
  ...
jinja2.exceptions.TemplateNotFound: 'item_detial.html' not found in search path: '.../templates'
```

- Read it from the bottom: the last line names the error. Above it, look for the last line with the name of **our** file.

Note:
The traceback of a web application is long: most of its lines are in the files of FastAPI and Starlette.
If the page cannot be reached, a mistake in the code has usually stopped the program: a SyntaxError, for example a missing colon. Correct it and save: the application starts again by itself.

---

<!-- .slide: class="exercise" -->
## Exercise 6: a form for a new film

<div class="columns steps"><div>

In `my-site` (Ctrl+C, `cd ../my-site`, `python main.py`):

1. `main.py`: the two lines with the imports, as in step 08: `FastAPI, Form, Request`, and `RedirectResponse`.
2. `templates/index.html`: below the list the heading *A new film*, and a `POST` form with the action `/films/add`, the fields `title` and `year`, and the button *Add*.
3. `main.py`: the function `add_film` for the route `/films/add`. Copy `add_item`, put it below `film_detail`, and change it: the fields are `title` and `year`, the list is `films`, the message *Type a title, and a year that is a whole number.*

Check it:

- Add *Alien*, 1979: it is the fourth film, and its page is `/films/3`. Press F5: it is not added again.
- Add a film with the year `abc`: the page of the error.

</div><div>

The result:

![The home page of my-site: 4 films, the last one is ALIEN (1979) - a classic, and below the list the form A new film](images/fastapi-exercise-6.png)

</div></div>

<details><summary>Solution</summary>

**`main.py`** - replace the line `from fastapi import FastAPI, Request`

```python
from fastapi import FastAPI, Form, Request
from fastapi.responses import RedirectResponse
```

**`main.py`** - add below the function `film_detail`

```python
@app.post("/films/add")
def add_film(request: Request, title: str = Form(""), year: str = Form("")):
    global films
    number = to_number(year)
    if title == "" or number < 0:
        values = {"message": "Type a title, and a year that is a whole number."}
        return templates.TemplateResponse(request, "error.html", values)
    films.append({"title": title, "year": number})
    return RedirectResponse("/", status_code=303)
```

**`templates/index.html`** - add above the last line, `{% endblock %}`

```html
<h2>A new film</h2>
<form method="post" action="/films/add">
    Title: <input name="title" size="20">
    Year: <input name="year" size="6">
    <button>Add</button>
</form>
```

The whole application after every exercise: [exercises/03-01-fastapi-jinja2](https://github.com/kartelj/ekof_dss/tree/main/exercises/03-01-fastapi-jinja2)

</details>

Note:
About 15 minutes.
The parameter title of add_film is a new, local variable: the global variable title of the site is not changed.

---

## Summary

- A dynamic page is built **on the server**, for every request: a route leads to a function, and the function fills a template.
- **Jinja2**: `{{ value }}`, `{% for %}`, `{% if %}`. A layout and an included menu keep what all the pages share in one place.
- The values of the user come only **in a request**: in the address, in the path, or in a form. They arrive as parameters of the function, and they are texts: our code checks them, and turns them into numbers.
- `GET` asks, `POST` changes - and then redirects to a `GET`.
- The server does not remember by itself: the state is in the global variables of the program - and in module 05 in a database.

Note:
Things to try, with step 08 running:
1. Add an item, and look at the source of the page.
2. Change the heading in templates/index.html, save the file, and refresh the page.
3. Type abc into the field of the price, and press Add.
4. Add the line print("added", name) to the function add_item, above its last line. Add an item and watch the terminal.

---

## Next: the actors application

> Module 04 is a ready-made application - *Vanity Fair*, a list of actors - with the ideas of this lecture.

| Step of module 04 | What it uses | In the shopping list |
|---|---|---|
| `01-actors-list` | a list of dictionaries, a loop, a layout | steps 03 to 05 |
| `02-actor-detail` | a page for every actor, a page for errors | step 07 |
| `03-actor-add` | a `POST` form, `to_number`, Post/Redirect/Get | steps 06 and 08 |
| `04-actor-edit` | a form that already shows the values | new |
| `05-actor-delete` | a button that deletes one actor | step 08 |

- Read it step by step, and run it. After it, module 05 moves the shopping list into a **database**.
- The larger assignment, a film site, comes at the end of the lecture on databases.

Note:
The application of module 04 has everything in one main.py, like the shopping list.

---

# Thanks for your attention!
