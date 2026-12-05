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
Demonstration: start step 09 of the shopping list (the next slides show how), add an item, and look at the source of the page. The new item is simply written in the HTML.

---

## What we will build: the shopping list, on the web

> In module 02 the shopping list was a program in the terminal. Now the same list becomes a web page.

<div class="columns"><div>

- The same data: a list of dictionaries with a `"name"` and a `"price"`, and the total from the same loop.
- The page shows the list, checks a budget, has a page for every item, and a form for a new item.
- **Ten small steps**. Every step is a complete application in its own folder: the previous step, plus **one** new idea.
- The steps: the folder `shopping-list` of `03-python-fastapi.zip`, from the page of the course.

</div><div>

![The finished shopping list in the browser: a menu, four items with links, the total, a form for the budget and a form for a new item](images/fastapi-add-post.png)

</div></div>

Note:
The shopping list of module 02 is the sample 11_shopping_list.py of 02-python-intro: the commands add and show, and the items as dictionaries with a name and a price.
The archive also has a larger application in its main folder: one page for every topic of module 02. It is mentioned at the end of this lecture.

---

## Ten steps

| Step | What the application can do now | What is new |
|---|---|---|
| `01-first-page` | show a page at an address | a route, a function, a template |
| `02-values` | show values from Python | `{{ ... }}`, the dot, filters |
| `03-list-for` | show the whole list, and its total | `{% for %}` |
| `04-if` | mark the expensive items | `{% if %}` |
| `05-layout` | give all the pages the same frame | a layout: `extends`, `block`, `include`; static files |
| `06-component` | show an item with a component | a macro |
| `07-budget-get` | check a budget that the user types | a `GET` form: values in the address |
| `08-item-path` | show a page for every item | values in the path; `404` |
| `09-add-post` | add an item, clear the list | a `POST` form; Post/Redirect/Get |
| `10-modules` | the same, in several files | pages with `APIRouter`; a service |

Note:
Steps 02 to 06 are about templates: what the page shows. Steps 07 to 09 are about the values that the user sends. Step 10 prepares the actors application of module 04, which has the same structure.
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

Python is installed from `python.org`. The other three are Python *packages*, installed with `pip` - once, in the first lecture:

```bash
python -m pip install -r requirements.txt
```

Note:
The packages are installed into Python itself, so they are there for every folder. The requirements.txt of the folder 03-python-fastapi (the archive 03-python-fastapi.zip of the course page) names the packages that the samples of the module need: FastAPI, Uvicorn, Jinja2, and python-multipart, which FastAPI needs for reading the data of forms. Running the line again does no harm: what is installed already is only checked.
It has no versions: pip installs the newest versions that work with our Python (3.12 or newer). On macOS the command is python3 -m pip.
A framework is a library that does the common work of one kind of programs. We do not call it: it calls our functions at the right moment.

---

## Step 01: an application is a folder

> We start with the smallest application that shows a page: one Python file, and the HTML of the pages in a folder of its own.

<div class="columns"><div>

```text
01-first-page/
    main.py
    templates/
        index.html
        about.html
```

- `main.py` is the program: the application.
- `templates` holds the HTML of the pages. Such a file is called a **template**.
- In this step the templates are plain HTML, as in module 01.

</div><div>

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

</div></div>

Sample: `03-python-fastapi/shopping-list/01-first-page`, the file `templates/index.html`

Note:
about.html is the same kind of page: the heading About, one sentence, and a link back to /.

---

## `main.py`, part 1: the beginning

> `main.py` has three parts: the beginning, the pages, and the start. The beginning is nearly the same in every application of this course.

```python
from pathlib import Path

import uvicorn
from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates

BASE_DIR = Path(__file__).parent  # the folder of this file

app = FastAPI(title="Shopping list")  # the application
templates = Jinja2Templates(directory=BASE_DIR / "templates")  # the template engine
```

- The `import` lines take what we need from the packages - as `import random` in module 02.
- `app` is **the application**: it keeps all the addresses that it answers.
- `templates` is **the template engine**: it reads the folder `templates`, next to `main.py`.

Sample: `shopping-list/01-first-page/main.py`

Note:
Path(__file__).parent is the folder of main.py, so the templates are found also when the program is started from another folder.
The students do not have to understand every name of these lines. They are copied from one application to the next.

---

## `main.py`, part 2: a route and its function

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
A route is the pair method + address. A request with the right address and the wrong method gets 405 Method Not Allowed.

---

## `main.py`, part 3: starting the server

> The last two lines start a web server: a program that runs, and waits for the requests of the browser.

```python
if __name__ == "__main__":
    uvicorn.run("main:app", port=8000, reload=True)
```

```text
cd shopping-list/01-first-page
python main.py
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
...
INFO:     127.0.0.1:55884 - "GET / HTTP/1.1" 200 OK
```

- The two lines run when the file is started with `python main.py`. `"main:app"` means: the variable `app` of the file `main.py`.
- Open `http://localhost:8000`. `localhost` (or `127.0.0.1`) means *this computer*, `8000` is the port of our server.
- The terminal shows a line for every request. `reload=True`: a saved change of a `.py` file restarts the application. **Ctrl+C** stops it.

Note:
The lines left out of the terminal: the folder that is watched for changes, and the start of the server process.
Only one application can use the port 8000. Stop the running step with Ctrl+C before the next one is started. Otherwise the new one usually stops with the message "address already in use"; if there is no message, the browser keeps showing the old application.
The line "GET /favicon.ico ... 404 Not Found": the browser asks for a small picture for its tab, and our application has none.
A changed template needs no restart: it is read again at the next request.

---

## The first page in the browser

> What does the browser receive? Exactly the HTML of the template - so far nothing is added to it.

<div class="columns"><div>

![The page of step 01 at localhost:8000: the heading Shopping list, one sentence, and the link About this application](images/fastapi-first-page.png)

</div><div>

- *View page source* (Ctrl+U) shows the file `index.html`, unchanged.
- The link asks for `/about`: the second route, the second function, the second template.
- An address without a route is answered by FastAPI itself: `localhost:8000/contact` shows `{"detail":"Not Found"}`, with the status `404`.

</div></div>

Note:
Demonstration: change the text of templates/index.html, save it, and refresh the page. Then add an empty line to main.py, save it, and watch the terminal: the application restarts.

---

## Step 02: the function sends values

> In step 01 the page is always the same: the function only sends a file. Now the function sends **values** to the template.

```python
title = "Shopping list"
item = {"name": "notebook", "price": 1250}  # a dictionary, as in module 02


@app.get("/")
def index(request: Request):
    return templates.TemplateResponse(request, "index.html", {"title": title, "item": item})
```

- The third argument of `TemplateResponse` is a **dictionary**: the names that the template can use, and their values.
- Here the template gets two values: the text `title`, and the dictionary `item`.
- The beginning of `main.py`, the route `/about` and the start are the same as in step 01.

Sample: `shopping-list/02-values/main.py`

---

## The template: places for the values

> The template of step 02 is the HTML of step 01, with places for the values that the function sends.

```html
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

Sample: `shopping-list/02-values/templates/index.html`

Note:
Everything outside of {{ }} is sent as it is written.
item.name is shorter than item["name"], which works in a template too.
The names in the dictionary of the function and in the template must be the same. A name that the function did not send is replaced by nothing, and no error is reported: check the spelling.
The same dot works for an object of a data class: actor.first_name in module 04.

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

1. Make a new folder `my-site`, and in it the folder `templates`.
2. Write `my-site/main.py` as in step 02, with `title = "My site"` and `film` - your favourite film - instead of `item`. The template `index.html` shows the title as a heading, and the sentence *My favourite film: ...*
3. Add the route `/about` with the template `about.html`: *This site was made by ...* and your name, which the function sends under the name `name`.
4. Start it with `python main.py`.

Check: `localhost:8000` and `localhost:8000/about` show your texts, `localhost:8000/contact` shows `{"detail":"Not Found"}`. *About 15 minutes.*

<details><summary>Solution</summary>

```python
title = "My site"
film = "Fargo"

@app.get("/")
def index(request: Request):
    return templates.TemplateResponse(request, "index.html", {"title": title, "film": film})

@app.get("/about")
def about(request: Request):
    return templates.TemplateResponse(request, "about.html", {"name": "Ana"})
```

```html
<!-- templates/index.html -->
<h1>{{ title }}</h1>
<p>My favourite film: {{ film }}</p>

<!-- templates/about.html -->
<p>This site was made by {{ name }}.</p>
```

- The beginning of `main.py` - the imports, `app` and `templates` - and its last two lines are the same as in step 01.

</details>

Note:
Typical mistakes: the folder templates is not next to main.py (the page answers "Internal Server Error", the terminal says TemplateNotFound); the packages are not installed (ModuleNotFoundError: No module named 'fastapi'); another application still runs on the port 8000 ("address already in use").

---

## Step 03: the list and its total, in Python

> A shopping list has more than one item. In module 02 it was a list of dictionaries: here it is the same.

```python
items = [  # a list of dictionaries, as in the shopping list of module 02
    {"name": "notebook", "price": 1250},
    {"name": "pen", "price": 120},
    {"name": "backpack", "price": 4500},
]


def total_price(items: list[dict]) -> int:
    """The sum of the prices of all the items."""
    total = 0
    for item in items:
        total = total + item["price"]
    return total
```

- `index` sends three values: `{"title": title, "items": items, "total": total}`.
- **Python calculates, the template shows**: the template gets the total.

Sample: `shopping-list/03-list-for/main.py`

Note:
The function index calls total = total_price(items) before it returns the template.
list[dict] is the type hint of a list of dictionaries (type hints: the lecture Introduction to Python).

---

## Repetition in a template: for

> The template does not know how many items there are. It repeats one piece of HTML for every item of the list.

```html
<h1>{{ title }}</h1>
<p>Things to buy: {{ items | length }}</p>
<ul>
    {% for item in items %}
    <li>{{ item.name }}: {{ item.price }} RSD</li>
    {% else %}
    <li>The list is empty.</li>
    {% endfor %}
</ul>
<p>Total: {{ total }} RSD</p>
```

- `{% ... %}` is a **statement**: it shows nothing, it controls the HTML around it.
- From `{% for %}` to `{% endfor %}`: repeated for every item, as in Python.
- After `{% else %}`: shown when the list is empty. `| length`: the number of items.

Sample: `shopping-list/03-list-for/templates/index.html`

Note:
In each pass of the loop, item is the current element of the list.
The page shows three list items: notebook: 1250 RSD, pen: 120 RSD, backpack: 4500 RSD, and Total: 5870 RSD. The rest of the template - the head of the page and the link About - is the same as in step 02.
To see "The list is empty.", write items = [] in main.py for a moment. Step 09 adds a button that clears the list.

---

## Step 04: decisions in a template: if

> Some items cost much more than others. The page marks every item of 1000 RSD or more.

<div class="columns"><div>

```html
{% for item in items %}
<li>
    {{ item.name }}: {{ item.price }} RSD
    {# an item of 1000 RSD or more is marked #}
    {% if item.price >= 1000 %}
    <strong>expensive</strong>
    {% endif %}
</li>
{% else %}
```

</div><div>

![The page of step 04: notebook and backpack are marked expensive, pen is not](images/fastapi-list-if.png)

</div></div>

- From `{% if ... %}` to `{% endif %}`: sent only when the condition holds.
- Conditions as in Python: `==`, `<`, `>=`, `and`, `or`, `not` ... Also `{% else %}`.
- `{# ... #}` is a **comment** of the template: it is not sent to the browser.

Sample: `shopping-list/04-if/templates/index.html`

Note:
Only this template has changed since step 03. The other operators: != (not equal), <=, >. There is also {% elif %}, as elif in Python.
The decision is made on the server. The browser never sees the if: it receives the word expensive, or nothing.
An HTML comment (with <!-- -->) in a template is sent to the browser like any other text, and everybody can read it in the source of the page.

---

<!-- .slide: class="exercise" -->
## Exercise 2: a list of films

In `my-site`:

1. In `main.py`, send this list of dictionaries to `index.html` under the name `films`:

```python
films = [{"title": "Fargo", "year": 1996}, {"title": "Amélie", "year": 2001}, {"title": "Heat", "year": 1995}]
```

2. In `index.html`: the sentence *3 films* (the filter `length`), then a list: every title in capital letters, with its year; after a film made before 2000 the words *- a classic*; for an empty list *No films yet.*

Expected: `FARGO (1996) - a classic`, `AMÉLIE (2001)`, `HEAT (1995) - a classic`. *About 10 minutes.*

<details><summary>Solution</summary>

```python
    return templates.TemplateResponse(request, "index.html", {"title": title, "film": film, "films": films})
```

```html
<p>{{ films | length }} films</p>
<ul>
    {% for f in films %}
    <li>{{ f.title | upper }} ({{ f.year }}){% if f.year < 2000 %} - a classic{% endif %}</li>
    {% else %}
    <li>No films yet.</li>
    {% endfor %}
</ul>
```

- `f.title` is the value under the key `"title"` of the dictionary `f`, as `item.name` in the shopping list.

</details>

Note:
To see the text "No films yet.", the students can write films = [] for a moment.

---

## Step 05: a frame for all the pages

> Every page repeats the same head. What all the pages share is written once: in a **layout**.

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <title>{% block title %}Shopping list{% endblock %}</title>
    <link rel="stylesheet" href="/static/css/site.css">
</head>
<body>
    {% include "menu.html" %}
    <main>
        {% block content %}{% endblock %}
    </main>
    <footer>Developing Software Solutions</footer>
</body>
</html>
```

- `{% block %}...{% endblock %}`: a place that a page fills - `title`, `content`.
- The text in a block of the layout is used when a page does not fill it.

Sample: `shopping-list/05-layout/templates/layout.html`

Note:
index.html and about.html of step 04 repeat the head of the page and the links; every new page would repeat them again, and a change would have to be made in every file.
The include of the menu and the style sheet: the next slides.

---

## A page fills the blocks

> With the layout, a page contains only what is special for it.

<div class="columns"><div>

```html
{% extends "layout.html" %}

{% block title %}About{% endblock %}

{% block content %}
<h1>About</h1>
<p>A small web application, made in the DSS course.</p>
{% endblock %}
```

</div><div>

- `{% extends "layout.html" %}`: this page is the layout, with its blocks filled.
- `about.html` fills both blocks. `index.html` fills only `content` - its loop of step 04 - so its title is *Shopping list*, from the layout.
- Everything outside of the blocks is left out: the head, the menu and the footer come from the layout.

</div></div>

Sample: `shopping-list/05-layout/templates/about.html`, `index.html`

Note:
Demonstration: change something in layout.html, save it, and refresh: all the pages change.

---

## The layout and the page together

> For every request, Jinja2 puts the layout and the page together again: the browser always gets one complete page.

![The layout gives the frame: the place for the title, the menu, the place for the content, and the footer. The page about.html fills the two blocks. The browser receives one complete page: the title About, the menu, the content and the footer.](images/jinja-layout-blocks.svg)

Note:
The browser never sees the blocks: they are filled on the server.

---

## A piece in its own file: include

> The menu is a piece of the layout with a job of its own. It is easier to find, and to change, in a file of its own.

```html
<nav>
    <a href="/">Shopping list</a>
    <a href="/about">About</a>
</nav>
```

- This is `templates/menu.html`. The layout puts it in its place with `{% include "menu.html" %}`.
- An included template is inserted as it is, and it can use the same values as the page.
- A new page of the application gets its link here - in one file, for all the pages.

Sample: `shopping-list/05-layout/templates/menu.html`

---

## Static files: the style sheet

> The layout links a style sheet, as the pages of module 01 did. The style sheet is not a template: it is sent as it is.

<div class="columns"><div>

```text
05-layout/
    main.py
    static/
        css/
            site.css
    templates/
        layout.html
        menu.html
        index.html
        about.html
```

</div><div>

![The page of step 05: the menu Shopping list and About, the list with the expensive items in red, the total, and the footer](images/fastapi-layout.png)

</div></div>

```python
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")
```

- This line of `main.py` says: an address that starts with `/static` is answered with a file of the folder `static`. So `/static/css/site.css` is the file `static/css/site.css`.

Note:
The line needs the import from fastapi.staticfiles import StaticFiles.
Static files - style sheets, pictures - are sent unchanged, like the pages of the first part of the course. Bootstrap can be linked from a CDN in the layout, as in module 01.

---

## Step 06: a component

> One item of the list is a piece with a job of its own. Like a function in Python, it gets a name and a file of its own.

<div class="columns"><div>

```html
{% macro ShoppingItem(item) %}
<li>
    {{ item.name }}: {{ item.price }} RSD
    {% if item.price >= 1000 %}
    <strong>expensive</strong>
    {% endif %}
</li>
{% endmacro %}
```

</div><div>

```html
{% extends "layout.html" %}
{% from "components/item.html" import ShoppingItem %}

{% block content %}
<h1>{{ title }}</h1>
<p>Things to buy: {{ items | length }}</p>
<ul>
    {% for item in items %}
    {{ ShoppingItem(item) }}
    {% else %}
```

</div></div>

- A **component**: a piece of a page, written once, used wherever it is needed.
- A Jinja2 **macro**: a name and parameters, like a function. It makes HTML.
- `index.html` imports it from `components/item.html`, and calls it in the loop.

Sample: `shopping-list/06-component/templates`

Note:
Every word in the name of a component starts with a capital letter: ShoppingItem. Module 04 has Actors, ActorDetail, AppMessages.
The rest of index.html - the end of the list and the total - is the same as in step 05.
A macro sees only its parameters, not the other values of the page. The values inside it are escaped as everywhere else.
In step 08 the component gets a second parameter, and every item becomes a link: the change is made in one place only.

---

<!-- .slide: class="exercise" -->
## Exercise 3: a layout and a component

In `my-site`:

1. `templates/layout.html`: a whole HTML page with the block `title` (by default *My site*) inside `<title>`, a menu with the links *Home* (`/`) and *About* (`/about`), the block `content`, and the footer *Made in the DSS course*.
2. `index.html` and `about.html` extend the layout. `about.html` sets the title *About*.
3. The component `FilmItem(film)` in `templates/components/film.html` makes one `<li>` of the list. The loop of `index.html` uses it.

Check: both pages have the menu and the footer; on the page About the tab of the browser says *About*; the list looks as before. *About 15 minutes.*

<details><summary>Solution</summary>

<div class="columns"><div>

```html
<!DOCTYPE html>
<html>
<head>
<title>{% block title %}My site{% endblock %}</title>
</head>
<body>
    <nav>
        <a href="/">Home</a> |
        <a href="/about">About</a>
    </nav>
    {% block content %}{% endblock %}
    <footer>Made in the DSS course</footer>
</body>
</html>
```

```html
{% extends "layout.html" %}
{% block title %}About{% endblock %}
{% block content %}
<p>This site was made by {{ name }}.</p>
{% endblock %}
```

</div><div>

```html
{% macro FilmItem(film) %}
<li>
    {{ film.title | upper }} ({{ film.year }})
    {% if film.year < 2000 %} - a classic{% endif %}
</li>
{% endmacro %}
```

```html
{% extends "layout.html" %}
{% from "components/film.html" import FilmItem %}

{% block content %}
<h1>{{ title }}</h1>
<p>{{ films | length }} films</p>
<ul>
    {% for f in films %}
    {{ FilmItem(f) }}
    {% else %}
    <li>No films yet.</li>
    {% endfor %}
</ul>
{% endblock %}
```

</div></div>

</details>

---

## Getting values from the user

> Until now every value came from our Python code. Now the user sends values - but a page has no connection with our variables.

- When the user types into a field, nothing happens on the server. The values come in the **next request**: when the user clicks a link or sends a form.

| The value travels in | Example of a request | The function receives it as |
|---|---|---|
| the query (a `GET` form, a link) | `GET /?budget=6000` | `budget: int` |
| the path | `GET /items/2` | `number: int` |
| the body (a `POST` form) | `POST /items/add` with `name=milk&price=150` | `name: Annotated[str, Form()]` |

- In all three cases the values arrive as **parameters** of our function. The next three steps show them one by one.

Note:
The names in a form (the attribute name of every field) and the pairs name=value were explained in the lecture on HTML.
There is no automatic connection between a field of the page and a variable of the program. Every value makes a round trip: variable, template, page, request, parameter.

---

## Step 07: a GET form - the budget

> *Is my budget enough for the list?* A question that changes nothing is sent with `GET`: its values travel in the address.

```html
<form method="get" action="/">
    My budget: <input name="budget" value="{{ budget }}" size="6"> RSD
    <button>Check</button>
</form>
```

```python
@app.get("/")
def index(request: Request, budget: int = 5000):
    total = total_price(items)
    return templates.TemplateResponse(
        request, "index.html", {"title": title, "items": items, "total": total, "budget": budget}
    )
```

- The parameter `budget` gets the value of the field **with the same name**.
- `budget: int`: FastAPI turns the text `6000` into a number. `= 5000`: no budget sent.

Sample: `shopping-list/07-budget-get`

---

## The page answers the question

> The function sends the budget back to the template. The template compares it with the total.

```html
{% if total <= budget %}
<p>The budget is enough: {{ budget - total }} RSD remain.</p>
{% else %}
<p>The budget is too small: {{ total - budget }} RSD are missing.</p>
{% endif %}
```

- `{% else %}` of an `if`: the HTML that is sent when the condition does not hold - as `else:` in Python.
- `budget` is also the value of the field (`value="{{ budget }}"`): the form shows the number that was sent.
- Nothing is changed on the server, and nothing is remembered: the budget lives only in the address.

Sample: `shopping-list/07-budget-get/templates/index.html`

Note:
The form is in templates/index.html, below the total.
The total of the three items is 5870 RSD. Without a budget in the address, the page uses 5000, and 870 RSD are missing.

---

## The answer to a GET form

> The button sends the form: the browser asks for a new page, with the value of the field in the address.

<div class="columns"><div>

![The page of step 07 after the budget 6000 was sent: the address localhost:8000/?budget=6000, the field shows 6000, and the sentence The budget is enough: 130 RSD remain.](images/fastapi-budget-get.png)

</div><div>

- The address bar shows the request: after the `?` come the fields of the form as `name=value`, separated by `&`.
- The page is new, made by the function `index`: it got `budget = 6000`, and sent it back into the field.
- This address can be saved, or sent to somebody: it gives the same page again.

</div></div>

Note:
6000 - 5870 = 130.
Demonstration: change the number in the address bar by hand, and press Enter: the same page, for another budget. A link can carry values in the same way: <a href="/?budget=10000">.

---

## Conversion and validation

> What happens when the user types `abc` where a number is expected?

```text
http://localhost:8000/?budget=abc
```

```json
{"detail":[{"type":"int_parsing","loc":["query","budget"],
  "msg":"Input should be a valid integer, unable to parse string as an integer","input":"abc"}]}
```

- FastAPI converts every value to the type of its parameter. The text `abc` cannot become an `int`.
- Our function **is not called at all**. The answer is `422 Unprocessable Content`, with this message in JSON: where the value was (`query`, `budget`) and what is wrong with it.
- The same happens for `5000.50` (an `int` has no decimals). So inside the function we can rely on the types: `budget` is always a whole number.

Note:
The browser shows the JSON in one line; it is broken in two on the slide.
An empty field of a GET form arrives as an empty text and is reported like abc. "Field required" is reported when a parameter without a default value is not in the address at all.
With Python 3.12 the status line says 422 Unprocessable Entity - the older name of the same code.

---

## Step 08: values in the path - a page for every item

> Every item deserves a page of its own, with an address of its own: `/items/0`, `/items/1`, `/items/2` ...

```python
@app.get("/items/{number}")
def item_detail(request: Request, number: int):
    if number < 0 or number >= len(items):
        raise HTTPException(status_code=404, detail="Item not found")
    item = items[number]
    price_with_vat = round(item["price"] * 1.2, 2)
    return templates.TemplateResponse(
        request, "item_detail.html", {"item": item, "price_with_vat": price_with_vat}
    )
```

- `{number}` in the route is a place for a value. The value goes to the parameter with the same name, as a whole number (`int`).
- The number is the position of the item in the list, counted from 0. For a number that is not in the list, `raise HTTPException(...)` stops the function, and FastAPI answers `404 Not Found`.

Sample: `shopping-list/08-item-path/main.py`

Note:
HTTPException is imported from fastapi, like FastAPI and Request.
raise stops the function with an error, as an error in a program stops it (module 02: catching errors). FastAPI turns this error into the answer {"detail":"Item not found"} with the status 404.
/items/abc gets 422, as in the previous slide: the value is in the path ("loc":["path","number"]).
The price with VAT is calculated and rounded in Python: in the template, a price like 333 * 1.2 would show as 399.59999999999997.

---

## A link for every item

> The list now leads to the pages of the items. The change is made in one place: the component.

<div class="columns"><div>

```html
{% macro ShoppingItem(number, item) %}
<li>
    <a href="/items/{{ number }}">{{ item.name }}</a>:
    {{ item.price }} RSD
    {% if item.price >= 1000 %}
    <strong>expensive</strong>
    {% endif %}
</li>
{% endmacro %}
```

```html
{% for item in items %}
{{ ShoppingItem(loop.index0, item) }}
```

</div><div>

![The page of the item number 2 at localhost:8000/items/2: the heading BACKPACK, Price: 4500 RSD, with VAT 5400.0 RSD, and the link Back to the list](images/fastapi-item-path.png)

- Inside a loop, `loop.index0` is the number of the pass, from 0: the position of the item.

</div></div>

Sample: `shopping-list/08-item-path/templates`

Note:
The page of an item is the template item_detail.html, which extends the layout like the other pages. It shows the name with the filter upper, the price, and price_with_vat, which the function has calculated.
loop.index counts from 1. loop.last is true in the last pass.

---

<!-- .slide: class="exercise" -->
## Exercise 4: the square of a number

In `my-site`, with the layout of Exercise 3:

1. The route `GET /square` with the parameter `n: int = 0`. Its page `square.html` has a GET form with the field `n` and a button, and the sentence *The square of 7 is 49.*
2. The route `GET /square/{n}`: the same page, for the number in the path.
3. Try `/square?n=7`, `/square/12`, `/square?n=abc` and `/square/abc`.

Expected: *The square of 7 is 49.* and *The square of 12 is 144.* For `abc` the answer is `422`, with the JSON message *Input should be a valid integer* - once for the `"query"`, once for the `"path"`. *About 10 minutes.*

<details><summary>Solution</summary>

```python
@app.get("/square")
def square(request: Request, n: int = 0):
    return templates.TemplateResponse(request, "square.html", {"n": n, "result": n * n})

@app.get("/square/{n}")
def square_in_path(request: Request, n: int):
    return templates.TemplateResponse(request, "square.html", {"n": n, "result": n * n})
```

```html
{% extends "layout.html" %}

{% block content %}
<form method="get" action="/square">
    Number: <input name="n" value="{{ n }}" />
    <button>Square</button>
</form>
<p>The square of {{ n }} is {{ result }}.</p>
{% endblock %}
```

- Without `= 0`, the address `/square` alone would get 422.

</details>

---

## Step 09: a POST form - a new item

> Adding an item **changes** the list. Such a request is sent with `POST`: its values travel in its body.

```html
<form method="post">
    Name: <input name="name" size="12">
    Price: <input name="price" size="6"> RSD
    <button formaction="/items/add">Add</button>
    <button formaction="/items/clear">Clear the list</button>
</form>
```

```python
@app.post("/items/add")
def add_item(name: Annotated[str, Form()], price: Annotated[int, Form()]):
    """Executed when the button Add is pressed: the new item is appended to the list."""
    items.append({"name": name, "price": price})
    return RedirectResponse("/", status_code=status.HTTP_303_SEE_OTHER)
```

- `@app.post(...)`: the route of a `POST`. Parameters: named as the fields.
- `Form()`: the value comes from the form. A price `abc`, an empty field: `422`.

Sample: `shopping-list/09-add-post`

Note:
The last line of the function: the next slide.
Annotated[int, Form()] is a whole number that FastAPI takes from the form. Without Form() it would look for the value in the address.
Annotated is imported from typing; Form and status from fastapi; RedirectResponse from fastapi.responses.
An empty field of a POST form is reported as "Field required": both fields are required, because the parameters have no default values.

---

## Post/Redirect/Get

> After a `POST`, the function sends no page: it sends the browser **back to the page**, which it asks for with a `GET`.

![A POST is answered with 303 See Other, and then the browser asks for the page with a GET](images/fastapi-post-redirect-get.svg)

```python
    return RedirectResponse("/", status_code=status.HTTP_303_SEE_OTHER)
```

- Every function for a `POST` ends so. F5 then repeats only the harmless `GET`.

Note:
Refreshing the page (F5) repeats the last request: with this line it is the GET of the page, never the change.
status.HTTP_303_SEE_OTHER is the number 303, written with a name.
The status code has to be given: without it RedirectResponse answers 307, and then the browser repeats the POST at the new address.
If the POST function returned the page itself, a refresh would send the form again (the browser asks first), and the item would be added once more.
A second advantage: the page is built in one place only, in the function index.

---

## Buttons: every button has its function

> A button cannot call a Python function. It sends its form to an address - and the route of that address leads to the function.

| The user | The request | The function |
|---|---|---|
| opens the page | `GET /` | `index` |
| presses *Add* | `POST /items/add` with `name=milk&price=150` | `add_item` |
| presses *Clear the list* | `POST /items/clear` | `clear_items` |

- `formaction` gives the address for one button. So two buttons can share one form - and its fields.
- A form with one button does not need it: the address is in the attribute `action` of the form, as in the budget form of step 07.

Note:
The whole application is a list of such rows: method + address, and the function that answers.
The button Clear the list sends the fields too; its function simply does not use them.

---

## Where does the list live between requests?

> HTTP is stateless, and the local variables of a function disappear when the function ends. The list has to live somewhere else.

```python
@app.post("/items/clear")
def clear_items():
    """Executed when the button Clear the list is pressed."""
    global items  # the function gives the variable of the module a new value
    items = []
    return RedirectResponse("/", status_code=status.HTTP_303_SEE_OTHER)
```

- What the application remembers is its **state**: here the global variable `items`.
- `items.append(...)` changes the list. `items = []` gives the name a new value: `global`.
- The list is **shared by all users**, and **reset when the program restarts**.

Sample: `shopping-list/09-add-post/main.py`

Note:
items is written in main.py outside of all the functions: a global variable. add_item only calls a method of the list (append), so it needs no global; clear_items assigns to the name, as in module 02.
Later the list moves into a service (step 10), and in module 06 into a database.
Demonstration: open the page in two different browsers - both show and change the same list.
With reload=True every saved change of a .py file restarts the program, and the list has its three items again.
Without global in clear_items, Python would make a new local variable items, and the list of the module would stay as it was - no error, but nothing is cleared.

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

## Automatic escaping

> The user can type anything into a form - also HTML. What does the page do with it?

<div class="columns"><div>

The name `<b>bread</b>`, added with the form, is shown as text:

![The list after adding the item with the name <b>bread</b>: the tags are shown as text, not as bold letters](images/fastapi-escaping.png)

</div><div>

The browser receives:

```html
<a href="/items/4">&lt;b&gt;bread&lt;/b&gt;</a>
```

</div></div>

- Every value is **escaped**: the characters that have a meaning in HTML are replaced (`<` by `&lt;`, `>` by `&gt;`, `&` by `&amp;`, and the quotation marks). The browser shows the text exactly as it was typed.
- Why it matters: without escaping, anybody could type HTML - or a script - into a form, and it would become a part of our page.

Note:
Demonstration: add an item with HTML in its name, then look at the source of the page.
Escaping is switched on by Jinja2Templates of FastAPI for the templates whose names end with .html.

---

<!-- .slide: class="exercise" -->
## Exercise 5: a poll

In `my-site`:

1. The page `GET /poll`: the question *Do you like Python?* and the line `Yes: 0 No: 0`. The two numbers are global variables.
2. One POST form with two buttons: *Yes* sends it to `/poll/yes`, *No* to `/poll/no`. Each function adds 1 to its number, and redirects to `/poll` with the status 303.
3. Press *Yes*, *Yes*, *No*. Then press F5. Open the page in a second browser. Then add an empty line to `main.py` and save it.

Expected: `Yes: 2 No: 1`; F5 changes nothing; the second browser shows the same numbers; after the save both are 0 again. *About 15 minutes.*

<details><summary>Solution</summary>

```python
yes_votes = 0
no_votes = 0

@app.get("/poll")
def poll(request: Request):
    return templates.TemplateResponse(request, "poll.html", {"yes": yes_votes, "no": no_votes})

@app.post("/poll/yes")
def vote_yes():
    global yes_votes
    yes_votes = yes_votes + 1
    return RedirectResponse("/poll", status_code=status.HTTP_303_SEE_OTHER)
```

```html
<h1>Do you like Python?</h1>
<p>Yes: {{ yes }} No: {{ no }}</p>
<form method="post">
    <button formaction="/poll/yes">Yes</button>
    <button formaction="/poll/no">No</button>
</form>
```

- `vote_no` is the same, with `no_votes`. A number is changed by an assignment, so both functions need `global`.

</details>

Note:
A frequent mistake: the function changes the number without global. Python then reports UnboundLocalError (the answer is 500 Internal Server Error), because the name yes_votes is local in the whole function.

---

## Step 10: the application in modules

> `main.py` of step 09 holds everything: the data, the calculations and five routes. A larger application is split into **modules** - files with one job each.

```text
10-modules/
    main.py                     creates the application and adds the pages to it
    templating.py               the template engine, shared by all the pages
    pages/
        shopping_list.py        the page /, and the functions of its two buttons
        item_detail.py          the page of one item: /items/0, /items/1 ...
        about.py                the page /about
    services/
        item_service.py         the list of the items, and the functions that work with it
    templates/                  the same templates as in step 09
    static/                     the same style sheet
```

- The application does exactly what step 09 does. Only the Python code is arranged differently.
- The actors application of module 04 has the same folders.

Sample: `shopping-list/10-modules`

Note:
pages and services are packages: folders of modules, each with a file __init__.py (module 02: Modules).
In module 04 the pages are split into modules in step 10, and the first service appears in step 08.

---

## One module per page: APIRouter

> A page is now a module of its own. Its routes are collected by a *router*, and `main.py` adds the routers to the application.

<div class="columns"><div>

```python
# pages/about.py
from fastapi import APIRouter, Request

from templating import templates

router = APIRouter()


@router.get("/about")
def show(request: Request):
    return templates.TemplateResponse(
        request, "about.html"
    )
```

</div><div>

```python
# main.py
from pages import about, item_detail, shopping_list
from templating import BASE_DIR

app = FastAPI(title="Shopping list")
# here the line app.mount(...) of step 05

app.include_router(shopping_list.router)
app.include_router(item_detail.router)
app.include_router(about.router)
```

</div></div>

- In a module of a page the routes are written `@router.get(...)`, `@router.post(...)`: an `APIRouter` collects them. `app.include_router(...)` adds them to the application.
- `templates` comes from the module `templating.py`, so that every page uses the same template engine.

Note:
The return of about.py is broken into three lines on the slide. main.py also imports uvicorn, FastAPI and StaticFiles at its beginning, and ends with the two lines that start the server, as before.
A new page: a module in pages, a template in templates, two lines in main.py (the import and include_router), and a link in menu.html.

---

## A service: the module that keeps the list

> The list, and the functions that work with it, move into one module. The pages only call its functions.

<div class="columns"><div>

```python
# services/item_service.py
_items = [
    {"name": "notebook", "price": 1250},
    {"name": "pen", "price": 120},
    {"name": "backpack", "price": 4500},
]


def get_items() -> list[dict]:
    """Returns all the items."""
    return _items


def add_item(name: str, price: int) -> None:
    """Appends a new item to the list."""
    _items.append({"name": name, "price": price})
```

</div><div>

- A **service** is a module with the functions that do one job for the pages.
- This one has five: `get_items`, `get_item`, `add_item`, `clear_items`, `total_price`.
- `_items`: the underscore says that only this module uses the variable. A page does not know where the items are kept.

</div></div>

Sample: `shopping-list/10-modules/services/item_service.py` - the list, and two of its five functions

Note:
get_item(number) returns the item, or None when there is no such item (module 02: a function that looks for something returns it, or None). clear_items needs global, as in step 09. total_price is the loop of step 03.
In module 06 the items of a service come from a database: the functions of the service are written anew, and the pages stay as they are.

---

## A page calls the service

> The page of an item asks the service for the item: `get_item` returns it, or `None` if there is no such item.

```python
# pages/item_detail.py
from fastapi import APIRouter, HTTPException, Request

from services import item_service
from templating import templates

router = APIRouter()


@router.get("/items/{number}")
def show(request: Request, number: int):
    item = item_service.get_item(number)
    if item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    price_with_vat = round(item["price"] * 1.2, 2)
    return templates.TemplateResponse(
        request, "item_detail.html", {"item": item, "price_with_vat": price_with_vat}
    )
```

Note:
The sample: shopping-list/10-modules/pages/item_detail.py. The page decides only what it shows; where the items are kept is the business of the service.

---

## One service for all the pages

> A module is loaded only once, so `_items` exists only once: every page works with the **same list**.

![Two pages call the functions of the one module services/item_service.py: get_items, add_item and get_item. The module has one variable _items; milk, added by the button Add, is there for every page.](images/fastapi-one-service.svg)

Note:
An item added on one page is there on every other.
If every page kept its own list, an item added on the page / would not exist on the page /items/3 - and every page would have to know how the items are kept.

---

## When something goes wrong

> Mistakes are normal while an application is written. The status of the answer says where to look.

| The browser shows | Status | The usual cause |
|---|---|---|
| `{"detail":"Not Found"}` | `404` | a mistake in the address: there is no such route (or our `HTTPException`) |
| `{"detail":[{"type":"int_parsing", ...` | `422` | a value cannot be converted, or it is missing |
| `Internal Server Error` | `500` | an error in our program: the details are in the **terminal** |

Step 08 without its check, for the address `/items/7` - the end of the traceback in the terminal:

```text
  File ".../shopping-list/08-item-path/main.py", line 53, in item_detail
    item = items[number]
           ~~~~~^^^^^^^^
IndexError: list index out of range
```

- Read it from the bottom: the last line names the error. Above it, look for the last line that mentions one of **our** files.

Note:
The traceback of a web application is long: most of its lines are in the files of FastAPI and Starlette. Only the end matters - the last line that mentions our file, and the error.
If no page opens at all, a mistake in the code has stopped the restart (usually a SyntaxError, for example a missing colon). The terminal shows the file and the line. Correct it and save: the application starts again by itself.
A wrong name of a template also ends as 500: the terminal says TemplateNotFound.

---

<!-- .slide: class="exercise" -->
## Exercise 6: a new page in a copy of step 10

1. `pages/stats.py`: the route `GET /stats`. It sends the template the number of the items and their total, from the functions of `item_service`.
2. `templates/stats.html` extends `layout.html`: *Items: 3, total: 5870 RSD.*
3. Add the page to the application: the import and `include_router` in `main.py`, and a link *Statistics* in `menu.html`.
4. A mistake on purpose: `"stat.html"` in `stats.py`. Read the browser and the terminal, then correct it.

Expected: *Statistics* in the menu; after adding an item, the numbers change; the mistake gives `Internal Server Error`, and the terminal ends with `jinja2.exceptions.TemplateNotFound: 'stat.html' not found in search path: ...` *About 15 minutes.*

<details><summary>Solution</summary>

<div class="columns"><div>

```python
# pages/stats.py
from fastapi import APIRouter, Request

from services import item_service
from templating import templates

router = APIRouter()


@router.get("/stats")
def show(request: Request):
    count = len(item_service.get_items())
    total = item_service.total_price()
    return templates.TemplateResponse(
        request, "stats.html", {"count": count, "total": total}
    )
```

</div><div>

```html
{% extends "layout.html" %}

{% block title %}Statistics{% endblock %}

{% block content %}
<h1>Statistics</h1>
<p>Items: {{ count }}, total: {{ total }} RSD.</p>
{% endblock %}
```

```python
# main.py
from pages import about, item_detail, shopping_list, stats
...
app.include_router(stats.router)
```

```html
<a href="/stats">Statistics</a>
```

</div></div>

</details>

---

## Summary

- A dynamic page is built **on the server**, for every request: a route leads to a function, and the function fills a template.
- **Jinja2**: `{{ value }}`, `{% for %}`, `{% if %}`; a layout and components keep every piece of HTML in one place.
- Values come from the user only **in a request** - in the query, in the path, or in the body of a form - and arrive as typed parameters of the function.
- `GET` asks, `POST` changes - and then redirects to a `GET`.
- The server does not remember by itself: the state lives in variables of the program - in a service, and in module 06 in a database.

Note:
Things to try, with step 09 running:
1. Add an item, and look at the source of the page.
2. Change the heading in templates/index.html, save the file, and refresh the page.
3. Change the price of the pen in main.py, save the file, and watch the terminal: the application restarts, and the list has its three items again.
4. Type abc into the field of the budget and press Check.
5. Add the line print("added", name) to the function add_item, before its return and with the same indentation. Add an item and watch the terminal.

---

## Next: the actors application

> Module 04 builds another application - *Vanity Fair*, a list of actors - with the ideas of this lecture.

| Step of module 04 | What it uses | In the shopping list |
|---|---|---|
| `01-actors-new` | a counter: a global variable, a `POST` form, Post/Redirect/Get | step 09 |
| `02-actors-display` | values in a template, a component | steps 02, 06 |
| `03-actors-model` | an object of a data class instead of a dictionary | (module 02) |
| `05-actors-list` | a list, and a loop in the template | step 03 |
| `06-actors-click` | a value in the address: `/?selected=3` | step 07 |
| `08-actors-service-data` | a service | step 10 |
| `10-actors-navigation` | pages with `APIRouter`, a value in the path | steps 08, 10 |
| `11-actors-service-add` | two buttons in one form | step 09 |

- `actor.first_name` - a field of an object of the data class `Actor` - is read with the same dot as `item.name`.

Note:
Data classes are the end of the lecture on Python (16_data_classes.py of 02-python-intro).
More samples: the main folder of 03-python-fastapi holds a larger application (python main.py there, then localhost:8000). It has a small page for every topic of module 02 - variables, decisions, loops, functions, lists, data classes - with forms, and its own pages for the errors 422 and 500.

---

<!-- .slide: class="exercise" -->
## Assignment: a small film site

A new application, started with `python main.py`, that uses the whole lecture:

1. A **layout**: the name of the site, a menu *Home - Films - Add a film*, a footer, and the style sheet `static/css/site.css`. Every page extends it, and sets its title.
2. `/`: how many films there are (`| length`).
3. `/films`: the films of a global list of dictionaries (title, year, director). The **component** `FilmItem` shows each one as a link to `/films/0`, `/films/1` ... (`loop.index0`).
4. `/films/{film_id}`: one film. For a number that does not exist: `raise HTTPException(status_code=404, detail="Film not found")`.
5. `/films/add`: a **POST** form (title, year, director). The film is added to the list, then **Post/Redirect/Get** to `/films`.

*About 45 minutes.*

Note:
The route GET /films/add has to be written before /films/{film_id}: otherwise FastAPI tries to turn "add" into a number and answers 422.
HTTPException is imported from fastapi, like Form.

---

<!-- .slide: class="exercise" -->
## Assignment: how to check it

- The home page says that there are 3 films, the page *Films* lists them, and every title leads to its own page.
- Add *Heat*, 1995, Michael Mann: it is the last film of the list, and its address is `/films/3`.
- Press F5 on the list after adding: the film is **not** added a second time.
- `/films/99` answers `{"detail":"Film not found"}` with the status 404.
- The year `abc` is refused with the status 422.
- Restart the program: the list has the three films of the beginning again.

A solution, with a short description: [exercises/03-01-fastapi-jinja2](https://github.com/kartelj/ekof_dss/tree/main/exercises/03-01-fastapi-jinja2)

---

# Thanks for your attention!
