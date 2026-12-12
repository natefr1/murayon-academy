"""SQL course (v2 lessons, SQLite through the Academy's Node runner). Run: python3 authoring/v2_sql.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v2lib import *  # noqa: F401,F403
import v2lib

COURSE.update(id='sql', lang='sql', file='main.sql', probe='')
COMMON[:] = [
    mistake(r'^\s*print\(|console\.log', 'SQL has no print: a SELECT shows its result.'),
    mistake(r'==', 'SQL compares with a single `=`.'),
    mistake(r'"[^"]*"\s*\)?\s*;?\s*$', 'Text values in SQL use single quotes: `\'RX-7\'`. Double quotes are for names.'),
]

# Shared sample data used by many lessons.
CARS = """CREATE TABLE cars (
  id INTEGER PRIMARY KEY,
  name TEXT NOT NULL,
  make TEXT NOT NULL,
  hp INTEGER,
  year INTEGER,
  price INTEGER
);
INSERT INTO cars (name, make, hp, year, price) VALUES
  ('RX-7 FC', 'Mazda', 200, 1989, 18000),
  ('RX-7 FD', 'Mazda', 255, 1993, 45000),
  ('S13', 'Nissan', 205, 1991, 15000),
  ('AE86', 'Toyota', 128, 1985, 25000),
  ('Supra', 'Toyota', 320, 1995, 70000),
  ('Miata', 'Mazda', 116, 1990, 9000);
"""

SHOP = CARS + """CREATE TABLE customers (
  id INTEGER PRIMARY KEY,
  name TEXT NOT NULL,
  city TEXT
);
INSERT INTO customers (name, city) VALUES
  ('Ava', 'Houston'), ('Sam', 'Austin'), ('Leo', 'Houston'), ('Mia', 'Dallas');
CREATE TABLE orders (
  id INTEGER PRIMARY KEY,
  customer_id INTEGER REFERENCES customers(id),
  part TEXT NOT NULL,
  amount INTEGER NOT NULL,
  ordered_on TEXT
);
INSERT INTO orders (customer_id, part, amount, ordered_on) VALUES
  (1, 'intake', 250, '2026-11-02'),
  (1, 'coilovers', 1200, '2026-11-20'),
  (2, 'turbo', 2500, '2026-11-05'),
  (3, 'seals', 90, '2026-12-01'),
  (1, 'exhaust', 600, '2026-12-03');
"""


def sql_start(setup):
    return setup + '\n'


for name, val in [('CARS', CARS), ('SHOP', SHOP), ('sql_start', sql_start)]:
    setattr(v2lib, name, val)
setattr(v2lib, 'sread', read)

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sqlc', 'x')
v2lib.include(HERE, *sorted(f for f in os.listdir(os.path.dirname(HERE)) if f.startswith('m') and f.endswith('.py')))
write_course()
