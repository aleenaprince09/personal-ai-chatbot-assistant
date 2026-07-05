"""
date_filters.py
----------------
Date-wise filtering functionality, as required by the project document.
"""

import sqlite3
from datetime import date, timedelta

DB_NAME = "hospital.db"


def get_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


def appointments_on_date(visit_date):
    """All appointments that happened on an exact date (YYYY-MM-DD)."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        """
        SELECT a.patient_id, p.name, a.visit_date, a.diagnosis, a.next_appointment
        FROM appointments a
        JOIN patients p ON a.patient_id = p.patient_id
        WHERE a.visit_date = ?
        ORDER BY p.name
        """,
        (visit_date,),
    )
    rows = [dict(r) for r in cursor.fetchall()]
    conn.close()
    return rows


def appointments_between(start_date, end_date):
    """All appointments that happened within a date range (inclusive)."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        """
        SELECT a.patient_id, p.name, a.visit_date, a.diagnosis, a.next_appointment
        FROM appointments a
        JOIN patients p ON a.patient_id = p.patient_id
        WHERE a.visit_date BETWEEN ? AND ?
        ORDER BY a.visit_date
        """,
        (start_date, end_date),
    )
    rows = [dict(r) for r in cursor.fetchall()]
    conn.close()
    return rows


def upcoming_appointments(within_days=7, today=None):
    """Patients whose next appointment falls within the next N days."""
    if today is None:
        today = date.today()
    end = today + timedelta(days=within_days)

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        """
        SELECT a.patient_id, p.name, a.next_appointment
        FROM appointments a
        JOIN patients p ON a.patient_id = p.patient_id
        WHERE a.next_appointment BETWEEN ? AND ?
        ORDER BY a.next_appointment
        """,
        (today.isoformat(), end.isoformat()),
    )
    rows = [dict(r) for r in cursor.fetchall()]
    conn.close()
    return rows


def medications_due_for_refill(within_days=7, today=None):
    """Patients whose next medicine purchase is due within the next N days."""
    if today is None:
        today = date.today()
    end = today + timedelta(days=within_days)

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        """
        SELECT m.patient_id, p.name, m.medicine, m.next_purchase
        FROM medications m
        JOIN patients p ON m.patient_id = p.patient_id
        WHERE m.next_purchase BETWEEN ? AND ?
        ORDER BY m.next_purchase
        """,
        (today.isoformat(), end.isoformat()),
    )
    rows = [dict(r) for r in cursor.fetchall()]
    conn.close()
    return rows