"""
database.py
------------
Run this ONCE to create hospital.db with all tables
and load it with sample patient data.

Usage:
    python database.py
"""

import sqlite3

DB_NAME = "hospital.db"


def create_tables(cursor):
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS patients(
        patient_id TEXT PRIMARY KEY,
        name TEXT NOT NULL,
        age INTEGER,
        gender TEXT,
        phone TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS allergies(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        patient_id TEXT,
        allergy TEXT,
        FOREIGN KEY (patient_id) REFERENCES patients(patient_id)
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS medications(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        patient_id TEXT,
        medicine TEXT,
        purchase_date TEXT,
        next_purchase TEXT,
        FOREIGN KEY (patient_id) REFERENCES patients(patient_id)
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS appointments(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        patient_id TEXT,
        visit_date TEXT,
        next_appointment TEXT,
        diagnosis TEXT,
        FOREIGN KEY (patient_id) REFERENCES patients(patient_id)
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS vitals(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        patient_id TEXT,
        blood_pressure TEXT,
        pulse INTEGER,
        weight REAL,
        FOREIGN KEY (patient_id) REFERENCES patients(patient_id)
    )
    """)


def seed_data(cursor):
    """Insert sample patients only if the table is currently empty,
    so re-running this script doesn't create duplicates."""

    cursor.execute("SELECT COUNT(*) FROM patients")
    count = cursor.fetchone()[0]
    if count > 0:
        print(f"Database already has {count} patients. Skipping seed.")
        return

    patients = [
        ("P1001", "John Doe", 45, "Male", "9876543210"),
        ("P1002", "Mary Smith", 30, "Female", "9876543211"),
        ("P1003", "Alex Roy", 52, "Male", "9876543212"),
        ("P1004", "Priya Nair", 38, "Female", "9876543213"),
        ("P1005", "Ahmed Khan", 60, "Male", "9876543214"),
        ("P1006", "Lakshmi Menon", 41, "Female", "9876543215"),
        ("P1007", "Ravi Kumar", 55, "Male", "9876543216"),
        ("P1008", "Fathima Beevi", 29, "Female", "9876543217"),
        ("P1009", "Sanjay Pillai", 47, "Male", "9876543218"),
        ("P1010", "Anjali Varma", 33, "Female", "9876543219"),
    ]
    cursor.executemany(
        "INSERT INTO patients VALUES (?,?,?,?,?)", patients
    )

    allergies = [
        ("P1001", "Penicillin"),
        ("P1001", "Dust"),
        ("P1002", "Seafood"),
        ("P1004", "Penicillin"),
        ("P1005", "Pollen"),
        ("P1006", "Penicillin"),
        ("P1007", "Dust"),
        ("P1009", "Latex"),
        ("P1010", "Seafood"),
    ]
    cursor.executemany(
        "INSERT INTO allergies (patient_id, allergy) VALUES (?,?)", allergies
    )

    medications = [
        ("P1001", "Metformin", "2026-06-01", "2026-07-01"),
        ("P1001", "Aspirin", "2026-06-15", "2026-07-15"),
        ("P1002", "Cetirizine", "2026-06-10", "2026-06-24"),
        ("P1003", "Amlodipine", "2026-06-05", "2026-07-05"),
        ("P1004", "Paracetamol", "2026-06-18", "2026-06-25"),
        ("P1005", "Insulin", "2026-06-12", "2026-07-12"),
        ("P1006", "Metformin", "2026-06-10", "2026-07-10"),
        ("P1007", "Atorvastatin", "2026-06-10", "2026-07-10"),
        ("P1008", "Folic Acid", "2026-06-14", "2026-07-14"),
        ("P1009", "Losartan", "2026-06-10", "2026-07-10"),
        ("P1010", "Cetirizine", "2026-06-20", "2026-07-04"),
    ]
    cursor.executemany(
        """INSERT INTO medications
           (patient_id, medicine, purchase_date, next_purchase)
           VALUES (?,?,?,?)""",
        medications,
    )

    # Several patients visiting on the SAME dates on purpose,
    # so the date-search page returns multiple results.
    appointments = [
        ("P1001", "2026-06-10", "2026-07-01", "Diabetes follow-up"),
        ("P1002", "2026-06-10", "2026-06-24", "Allergy check"),
        ("P1006", "2026-06-10", "2026-07-10", "Diabetes management"),
        ("P1007", "2026-06-10", "2026-07-10", "Cholesterol check"),
        ("P1009", "2026-06-10", "2026-07-10", "Hypertension"),

        ("P1003", "2026-06-12", "2026-07-05", "Hypertension"),
        ("P1005", "2026-06-12", "2026-07-12", "Diabetes management"),

        ("P1004", "2026-06-18", "2026-06-25", "Fever"),
        ("P1008", "2026-06-18", "2026-07-14", "Pregnancy checkup"),

        ("P1010", "2026-06-20", "2026-07-04", "Skin allergy"),
    ]
    cursor.executemany(
        """INSERT INTO appointments
           (patient_id, visit_date, next_appointment, diagnosis)
           VALUES (?,?,?,?)""",
        appointments,
    )

    vitals = [
        ("P1001", "120/80", 75, 70.0),
        ("P1002", "110/70", 68, 58.5),
        ("P1003", "140/90", 80, 82.0),
        ("P1004", "118/76", 72, 60.0),
        ("P1005", "130/85", 78, 75.0),
        ("P1006", "122/78", 74, 68.0),
        ("P1007", "138/88", 82, 79.5),
        ("P1008", "112/72", 70, 55.0),
        ("P1009", "128/84", 76, 77.0),
        ("P1010", "115/74", 69, 56.5),
    ]
    cursor.executemany(
        """INSERT INTO vitals
           (patient_id, blood_pressure, pulse, weight)
           VALUES (?,?,?,?)""",
        vitals,
    )

    print(f"Inserted {len(patients)} sample patients with related records.")


def main():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    create_tables(cursor)
    seed_data(cursor)

    conn.commit()
    conn.close()
    print(f"'{DB_NAME}' is ready.")


if __name__ == "__main__":
    main()