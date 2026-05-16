import sqlite3

# ------------- DATABASE CONNECTION -------------


def get_connection():
    # database file will be created if not exists
    conn = sqlite3.connect("patients.db")
    return conn

# ------------- CREATE TABLE -------------


def create_table():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS patients (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            mobile TEXT NOT NULL,
            age INTEGER NOT NULL,
            disease TEXT,
            medicine TEXT,
            dosage TEXT,
            visit_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()

# ------------- INSERT NEW RECORD -------------


def insert_patient(name, mobile, age, disease, medicine, dosage):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO patients (name, mobile, age, disease, medicine, dosage)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (name, mobile, age, disease, medicine, dosage))
    conn.commit()
    conn.close()

# ------------- FETCH HISTORY -------------


def get_patient_history(mobile):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM patients WHERE mobile = ?", (mobile,))
    rows = cursor.fetchall()
    conn.close()
    return rows

# ------------- FETCH ALL -------------


def get_all_patients():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM patients ORDER BY visit_date DESC")
    rows = cursor.fetchall()
    conn.close()
    return rows
