# Backend SQL validation

SQL checks for an orders database. A clean seed should pass. A dirty seed contains the defects the checks are written to catch: orphan orders, totals that do not match line items, duplicate emails, bad quantities, blank customer fields, and items that point at a missing product.

SQLite is created in a temp file when you run the script. Nothing is installed beyond Python 3.

## Run

```bash
python3 run_validations.py --data clean
python3 run_validations.py --data dirty
```

`clean` exits 0. `dirty` prints one row set per failed check and exits 1. Exit 1 here means the data is wrong, which is what the dirty sample is for.

## Layout

| Path | Contents |
| --- | --- |
| `schema/schema.sql` | customers, products, orders, order_items |
| `schema/seed_clean.sql` | rows that satisfy every check |
| `schema/seed_dirty.sql` | the same shop plus known bad rows |
| `validations/*.sql` | queries that return only the bad rows |
| `run_validations.py` | loads the database and prints pass or fail |

A check passes when its query returns no rows.
