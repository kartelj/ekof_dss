# 04 - The actors application, step by step

One web application - *Vanity Fair*, a list of actors - built in five small steps, with the ideas of the lecture
[Introduction to FastAPI and Jinja2](../../presentations/03-01-fastapi-jinja2.md).
Every folder is a complete application: it contains everything from the previous step, plus one new idea.

```text
cd 01-actors-list
python main.py
```

Then open <http://localhost:8000>. Only one step can run at a time (they all use the same port):
stop it with Ctrl+C before you start the next one.

| Step | What the application can do now | What is new | In the lecture |
|---|---|---|---|
| `01-actors-list` | show the actors in a table | a list of dictionaries, a loop, a layout - with the look of Bootstrap | steps 03 to 05 |
| `02-actor-detail` | show a page for every actor | the number in the address: `/actors/3`; the page `error.html` | step 07 |
| `03-actor-add` | add an actor | the page `/new` with a `POST` form; the values are checked with `to_number` and `if` | steps 06 and 08 |
| `04-actor-edit` | change the data of an actor | a form that already shows the values | new |
| `05-actor-delete` | delete an actor | a form with only a button | step 08 |

## The files

```text
main.py                        the list of the actors, and one function for every address
templates/layout.html          the frame of every page
templates/menu.html            the menu, a part of the layout
templates/index.html           the table of the actors
templates/actor_detail.html    the page of one actor
templates/new_actor.html       the form for a new actor
templates/error.html           the page with the message about an error
```

The addresses of the last step, `05-actor-delete`:

| Address | Function | What it does |
|---|---|---|
| `GET /` | `index` | shows the table of the actors |
| `GET /actors/3` | `actor_detail` | shows the form with the data of one actor |
| `GET /new` | `new_actor` | shows the empty form for a new actor |
| `POST /actors/add` | `add_actor` | checks the values, adds the actor, and goes back to `/` |
| `POST /actors/3/save` | `save_actor` | checks the values, changes the actor, and goes back to `/` |
| `POST /actors/3/delete` | `delete_actor` | deletes the actor, and goes back to `/` |

## What to look at

- **A form that already shows the values** (`04-actor-edit`). It is the form for a new actor, but every field has a
  value: `value="{{ actor.name }}"`. The address in `action` says which actor is changed. The function `save_actor`
  puts a new dictionary in the same place of the list.
- **What a step has changed.** In Visual Studio Code, click with the right button on `main.py` of one step and choose
  *Select for Compare*; then on `main.py` of the next step, and choose *Compare with Selected*.
- **The number in the address is the position in the list**, as in the shopping list. When an actor is deleted, all the
  actors after it move up by one place, and their addresses change. In a database every actor has a number of its own,
  which never changes.
- **The list is in the memory of the program**: the changes are lost when the application is restarted. In module 06
  the same application keeps its data in a database.
