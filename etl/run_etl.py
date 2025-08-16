import argparse
import json
import os
import sqlite3
from pathlib import Path
from urllib.request import urlopen

def load_source(source: str):
    """Load JSON data from a file path or URL."""
    if source.startswith('http://') or source.startswith('https://'):
        with urlopen(source) as resp:
            return json.load(resp)
    else:
        with open(source, 'r', encoding='utf-8') as f:
            return json.load(f)

def transform(users):
    """Transform raw user records into tuple format."""
    for u in users:
        yield (
            int(u.get('id')),
            u.get('name'),
            u.get('username'),
            u.get('email')
        )

def load(db_path: Path, rows):
    db_path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(db_path)
    with conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY,
                name TEXT,
                username TEXT,
                email TEXT
            )
            """
        )
        conn.executemany("INSERT OR REPLACE INTO users VALUES (?,?,?,?)", list(rows))
    conn.close()

def main():
    p = argparse.ArgumentParser(description='Simple ETL importing users JSON into SQLite')
    p.add_argument('--source', default=str(Path('data/users.json')),
                   help='File path or URL for JSON data')
    p.add_argument('--db', default=str(Path('datastore/data.db')),
                   help='Output SQLite database path')
    args = p.parse_args()

    data = load_source(args.source)
    rows = list(transform(data))
    load(Path(args.db), rows)
    print(f"Loaded {len(rows)} users into {args.db}")

if __name__ == '__main__':
    main()
