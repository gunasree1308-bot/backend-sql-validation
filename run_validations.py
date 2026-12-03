#!/usr/bin/env python3
"""Load a sample shop database and run the SQL checks in validations/."""

import argparse
import sqlite3
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SCHEMA = ROOT / "schema" / "schema.sql"
SEEDS = {
    "clean": ROOT / "schema" / "seed_clean.sql",
    "dirty": ROOT / "schema" / "seed_dirty.sql",
}
VALIDATIONS = ROOT / "validations"


def run_script(connection, path):
    connection.executescript(path.read_text(encoding="utf-8"))


def check(connection, path):
    sql = path.read_text(encoding="utf-8").strip()
    cursor = connection.execute(sql)
    columns = [item[0] for item in cursor.description]
    rows = cursor.fetchall()
    return columns, rows


def main(argv):
    parser = argparse.ArgumentParser(description="Run backend SQL validations")
    parser.add_argument("--data", choices=sorted(SEEDS), required=True)
    args = parser.parse_args(argv)

    files = sorted(VALIDATIONS.glob("*.sql"))
    if not files:
        print("No validation SQL files found", file=sys.stderr)
        return 2

    with tempfile.TemporaryDirectory() as tmp:
        database = Path(tmp) / "shop.db"
        connection = sqlite3.connect(database)
        try:
            run_script(connection, SCHEMA)
            run_script(connection, SEEDS[args.data])
            connection.commit()

            failed = 0
            print(f"data set: {args.data}")
            for path in files:
                columns, rows = check(connection, path)
                if rows:
                    failed += 1
                    print(f"FAIL  {path.name}  ({len(rows)} row(s))")
                    print("      " + " | ".join(columns))
                    for row in rows:
                        print("      " + " | ".join(str(value) for value in row))
                else:
                    print(f"PASS  {path.name}")
        finally:
            connection.close()

    if failed:
        print(f"{failed} check(s) failed")
        return 1
    print("all checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
