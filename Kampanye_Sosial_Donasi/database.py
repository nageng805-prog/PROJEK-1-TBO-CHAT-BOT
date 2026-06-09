import sqlite3
import os
from datetime import datetime

# ================= FOLDER DATABASE =================

os.makedirs("data", exist_ok=True)

DB_NAME = "data/donasi.db"

# ================= CREATE TABLE =================

def create_table():

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS donasi (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nama TEXT,
        kampanye TEXT,
        nominal INTEGER,
        metode TEXT,
        tanggal TEXT
    )
    """)

    conn.commit()
    conn.close()

# ================= SIMPAN DONASI =================

def simpan_donasi(nama, kampanye, nominal, metode):

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    tanggal = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    cursor.execute("""
    INSERT INTO donasi
    (nama, kampanye, nominal, metode, tanggal)
    VALUES (?, ?, ?, ?, ?)
    """, (nama, kampanye, nominal, metode, tanggal))

    conn.commit()
    conn.close()

# ================= TOTAL DONASI =================

def get_total_donasi():

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute("SELECT SUM(nominal) FROM donasi")

    total = cursor.fetchone()[0]

    conn.close()

    return total if total else 0