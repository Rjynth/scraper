import csv
import sqlite3
from typing import List, Dict


def save_to_csv(tenders: List[Dict], path: str):
    keys = tenders[0].keys() if tenders else []
    with open(path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=keys)
        writer.writeheader()
        writer.writerows(tenders)


def save_to_sqlite(tenders: List[Dict], path: str):
    conn = sqlite3.connect(path)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS tenders (
            number TEXT PRIMARY KEY,
            link TEXT,
            buyer TEXT,
            goods TEXT,
            end_date TEXT
        )
    ''')
    rows = [(t['number'], t['link'], t['buyer'], t['goods'], t['end_date']) for t in tenders]
    c.executemany('INSERT OR REPLACE INTO tenders VALUES (?,?,?,?,?)', rows)
    conn.commit()
    conn.close()