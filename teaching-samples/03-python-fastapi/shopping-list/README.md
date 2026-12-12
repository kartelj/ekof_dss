# The shopping list, step by step

The application of the lecture [Introduction to FastAPI and Jinja2](../../../presentations/03-01-fastapi-jinja2.md):
the shopping list of module 02 (`11_shopping_list.py`), now as a web page - built in eight small steps.
Every folder is a complete application: it contains everything from the previous step, plus one new idea.

In the lecture you build the same application in one folder of your own, by copying the code from the slides. These
folders are here to compare your files with them, or to start from the middle: copy the folder of a step, and go on
from there.

```text
cd 01-first-page
python main.py
```

Then open <http://localhost:8000>. Only one step can run at a time (they all use the same port):
stop it with Ctrl+C before you start the next one.

| Step | What the application can do now | What is new |
|---|---|---|
| `01-first-page` | show a page at an address, and a second one at `/about` | a route, a function, a template |
| `02-values` | show values from Python: a title and one item | `{{ ... }}`, the dot, an expression, a filter |
| `03-list-for` | show the whole list, and its total | `{% for %}`; the total is calculated in Python |
| `04-if` | mark the expensive items | `{% if %}` |
| `05-layout` | give all the pages the same frame, a menu and a style sheet | a layout (`extends`, `block`), `include`, the folder `static` |
| `06-budget-get` | check a budget that the user types | a `GET` form: `/?budget=6000`; `to_number` |
| `07-item-path` | show a page for every item | a value in the address: `/items/2`; a page for errors |
| `08-add-post` | add an item, clear the list | a `POST` form, `Form("")`, `global`, `RedirectResponse` |

To see what a step has changed, compare two files in Visual Studio Code: click with the right button on `main.py` of
one step and choose *Select for Compare*; then on `main.py` of the next step, and choose *Compare with Selected*.

The items are kept in the memory of the program: the changes are lost when the application is restarted. In module 05
the same application keeps them in a database.
