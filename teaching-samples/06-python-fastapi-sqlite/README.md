# 06 - The complete system: a web application with a database

The actors application of module 04, with its data in a SQLite database:

```text
browser  <-- HTML -->  web application  <-- SQL -->  database
                       localhost:8000                actors.db
```

Every folder is a complete application. Start it in its folder:

```text
cd 01-actors-db
python main.py
```

Then open <http://localhost:8000>. The first start makes the database `actors.db` in the folder of the application,
from the scripts `database/create-tables.sql` and `database/insert-data.sql`. To start again with the first data,
stop the application and delete `actors.db`.

| Step | Content |
|---|---|
| `01-actors-db` | the last step of module 04, with the actors in the table `actor` instead of a list in memory |
| `02-actors-countries-db` | actors and countries, both with all the operations; an actor refers to its country by the foreign key `country_id` |

## What to look at

- **The pages hardly changed.** Compare `01-actors-db` with `04-python-fastapi-actors/13-actors-service-search`:
  the functions of `services/actor_service.py` have the same names, but they send SQL to the database
  (`database.py` opens the connections). The page that saves an actor has one new line, `actor_service.update(actor)`:
  in module 04 the list in memory was the data, now the change has to be written into the database.
- **Nothing is lost at a restart.** Add an actor, stop the application, start it again: the actor is still there.
- **The database guards its rules** (`02-actors-countries-db`). Try to delete a country that still has actors, or to
  add a second country with the code `US`, and look at the messages: the DBMS refuses the change, and the service
  shows the reason.
- **The SQL of module 05**: the services read with `SELECT` (in step 02 with a join of `actor` and `country`), and
  change the data with `INSERT`, `UPDATE` and `DELETE`, always with parameters (`?`).
