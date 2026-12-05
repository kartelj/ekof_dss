# The shopping list, step by step

The application of the lecture [Introduction to FastAPI and Jinja2](../../../presentations/03-01-fastapi-jinja2.md):
the shopping list of module 02 (`11_shopping_list.py`), now as a web page - built in ten small steps.
Every folder is a complete application: it contains everything from the previous step, plus one new idea.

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
| `04-if` | mark the expensive items | `{% if %}`, a comment `{# ... #}` |
| `05-layout` | give all the pages the same frame, a menu and a style sheet | a layout (`extends`, `block`), `include`, static files |
| `06-component` | show an item with a component | a macro: `ShoppingItem` in `templates/components/item.html` |
| `07-budget-get` | check a budget that the user types | a `GET` form: `/?budget=6000` |
| `08-item-path` | show a page for every item | a value in the path: `/items/2`; `404` |
| `09-add-post` | add an item, clear the list | a `POST` form, two buttons, Post/Redirect/Get, `global` |
| `10-modules` | the same as step 09 | the code in modules: pages with `APIRouter`, a service |

To see what a step has changed, compare its folder with the previous one, for example with
`diff -r 08-item-path 09-add-post` (or with the folder comparison of your editor).

The items are kept in the memory of the program: the changes are lost when the application is restarted.
