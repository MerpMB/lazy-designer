# Lazy Designer ETL

This monorepo contains a simple Extract-Transform-Load (ETL) script that
imports user data from an external JSON source into a SQLite datastore.

## Structure

- `data/` – example JSON payload used as the ETL source.
- `datastore/` – location of the generated SQLite database.
- `etl/` – Python ETL script.

## Requirements

Python 3.10+ is required. All used modules (`sqlite3`, `urllib`, `argparse`)
are part of the Python standard library, so no additional packages are
necessary.

## Running the ETL

Run the ETL from the repository root:

```bash
python etl/run_etl.py
```

By default it loads `data/users.json` and creates/updates
`datastore/data.db`.

Custom source or database path can be supplied:

```bash
python etl/run_etl.py --source https://jsonplaceholder.typicode.com/users --db datastore/custom.db
```

After running, the database will contain a `users` table with
columns `id`, `name`, `username` and `email`.

To inspect the database contents:

```bash
sqlite3 datastore/data.db 'SELECT * FROM users LIMIT 5;'
```
