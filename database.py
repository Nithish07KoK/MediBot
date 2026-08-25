import sqlite3
from datetime import datetime


DATABASE = "appointments.db"


def create_database():
    connection = sqlite3.connect(DATABASE)

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS appointments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            patient_name TEXT NOT NULL,
            department TEXT NOT NULL,
            doctor TEXT NOT NULL,
            appointment_date TEXT NOT NULL,
            appointment_time TEXT NOT NULL,
            status TEXT DEFAULT 'Booked',
            created_at TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()


def book_appointment(
    patient_name,
    department,
    doctor,
    appointment_date,
    appointment_time
):
    connection = sqlite3.connect(DATABASE)

    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO appointments
        (
            patient_name,
            department,
            doctor,
            appointment_date,
            appointment_time,
            status,
            created_at
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        patient_name,
        department,
        doctor,
        appointment_date,
        appointment_time,
        "Booked",
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))

    appointment_id = cursor.lastrowid

    connection.commit()
    connection.close()

    return appointment_id


def get_appointments(patient_name):
    connection = sqlite3.connect(DATABASE)

    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            id,
            department,
            doctor,
            appointment_date,
            appointment_time,
            status
        FROM appointments
        WHERE patient_name = ?
        ORDER BY appointment_date, appointment_time
    """, (patient_name,))

    appointments = cursor.fetchall()

    connection.close()

    return appointments


def cancel_appointment(appointment_id):
    connection = sqlite3.connect(DATABASE)

    cursor = connection.cursor()

    cursor.execute("""
        UPDATE appointments
        SET status = 'Cancelled'
        WHERE id = ?
    """, (appointment_id,))

    connection.commit()

    updated = cursor.rowcount

    connection.close()

    return updated
