"""
server.py
---------
Main Flask application — this runs the website.

Routes:
    /                -> patient ID search page
    /search           -> handles the search form (POST)
    /patient/<id>    -> direct link to a patient's page
    /ask              -> chatbot endpoint (POST, called via JS fetch)
    /date-search       -> search appointments by an exact date
    /upcoming          -> patients with appointments in the next 30 days
    /refills           -> patients due for a medicine refill in 30 days

Run:
    python server.py
Then open:
    http://127.0.0.1:5000
"""

from flask import Flask, render_template, request, jsonify
import sqlite3
from date_filters import appointments_on_date, upcoming_appointments, medications_due_for_refill

app = Flask(__name__)
DB_NAME = "hospital.db"


def get_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row  # lets us access columns by name
    return conn


def fetch_patient_bundle(patient_id):
    """Fetch a patient and everything related to them.
    Returns None if the patient does not exist."""
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM patients WHERE patient_id = ?", (patient_id,)
    )
    patient = cursor.fetchone()

    if patient is None:
        conn.close()
        return None

    cursor.execute(
        "SELECT allergy FROM allergies WHERE patient_id = ?", (patient_id,)
    )
    allergies = [row["allergy"] for row in cursor.fetchall()]

    cursor.execute(
        """SELECT medicine, purchase_date, next_purchase
           FROM medications WHERE patient_id = ?
           ORDER BY purchase_date DESC""",
        (patient_id,),
    )
    medications = [dict(row) for row in cursor.fetchall()]

    cursor.execute(
        """SELECT visit_date, next_appointment, diagnosis
           FROM appointments WHERE patient_id = ?
           ORDER BY visit_date DESC""",
        (patient_id,),
    )
    appointments = [dict(row) for row in cursor.fetchall()]

    cursor.execute(
        "SELECT blood_pressure, pulse, weight FROM vitals WHERE patient_id = ?",
        (patient_id,),
    )
    vitals = cursor.fetchone()
    vitals = dict(vitals) if vitals else None

    conn.close()

    return {
        "patient": dict(patient),
        "allergies": allergies,
        "medications": medications,
        "appointments": appointments,
        "vitals": vitals,
    }


@app.route("/")
def home():
    """Patient ID search page."""
    error = request.args.get("error")
    return render_template("index.html", error=error)


@app.route("/search", methods=["POST"])
def search():
    """Handle the search form submit, then render the result."""
    patient_id = request.form.get("patient_id", "").strip().upper()
    data = fetch_patient_bundle(patient_id)

    if data is None:
        return render_template(
            "index.html", error=f"No patient found with ID '{patient_id}'."
        )

    return render_template("patient.html", **data)


@app.route("/patient/<patient_id>")
def patient_page(patient_id):
    """Direct link to a patient's page, e.g. /patient/P1001"""
    data = fetch_patient_bundle(patient_id.upper())
    if data is None:
        return render_template(
            "index.html", error=f"No patient found with ID '{patient_id}'."
        )
    return render_template("patient.html", **data)


# ---------------------------------------------------------------------------
# CHATBOT LOGIC (Week 1 style: rule-based, no AI yet)
# ---------------------------------------------------------------------------
def answer_question(patient_id, question):
    """
    Rule-based chatbot. Looks for keywords in the question and answers
    using the patient's data pulled fresh from the database.

    This version recognizes many different ways of phrasing the same
    question, without using any AI. To upgrade to a real LLM later
    (Week 3), see ai_chat.py for a ready-made example.
    """
    data = fetch_patient_bundle(patient_id)
    if data is None:
        return f"I couldn't find a patient with ID {patient_id}."

    q = question.lower()
    patient = data["patient"]

    # ---------- Allergies ----------
    allergy_words = ["allerg", "reaction to", "sensitive to", "can't take", "cannot take"]
    if any(w in q for w in allergy_words):
        if data["allergies"]:
            return f"{patient['name']} is allergic to: {', '.join(data['allergies'])}."
        return f"{patient['name']} has no recorded allergies."

    # ---------- Medication / refill ----------
    medicine_words = [
        "medic", "drug", "refill", "purchase", "prescription",
        "tablet", "pill", "dose", "medicine", "taking"
    ]
    if any(w in q for w in medicine_words):
        if not data["medications"]:
            return f"No medication records found for {patient['name']}."
        lines = [
            f"{m['medicine']} (last purchased {m['purchase_date']}, "
            f"next purchase due {m['next_purchase']})"
            for m in data["medications"]
        ]
        return "Medications:\n" + "\n".join(lines)

    # ---------- All visit history ----------
    history_words = ["all visit", "visit history", "every time", "every visit", "all the times"]
    if any(w in q for w in history_words):
        if not data["appointments"]:
            return f"No appointment records found for {patient['name']}."
        lines = [
            f"{a['visit_date']} — {a['diagnosis']}"
            for a in data["appointments"]
        ]
        return f"{patient['name']}'s visit history:\n" + "\n".join(lines)

    # ---------- When did they come / last visit ----------
    came_words = ["come", "came", "visited", "showed up", "checked in", "admit"]
    when_words = ["when", "what date", "which date", "last time"]
    if any(c in q for c in came_words) or ("hospital" in q and any(w in q for w in when_words)):
        if not data["appointments"]:
            return f"No appointment records found for {patient['name']}."
        latest = data["appointments"][0]
        return f"{patient['name']} last came to the hospital on {latest['visit_date']}."

    # ---------- Next appointment ----------
    next_words = ["next appointment", "next visit", "upcoming appointment", "follow up", "follow-up", "due back"]
    if any(w in q for w in next_words):
        if not data["appointments"]:
            return f"No appointment records found for {patient['name']}."
        latest = data["appointments"][0]
        return f"{patient['name']}'s next appointment is on {latest['next_appointment']}."

    # ---------- Vitals ----------
    vitals_words = ["vital", "blood pressure", "bp", "pulse", "heart rate", "weight"]
    if any(w in q for w in vitals_words):
        if not data["vitals"]:
            return f"No vitals recorded for {patient['name']}."
        v = data["vitals"]
        return (
            f"BP: {v['blood_pressure']}, Pulse: {v['pulse']}, "
            f"Weight: {v['weight']} kg."
        )

    # ---------- Diagnosis / sickness / condition ----------
    diagnosis_words = [
        "diagnos", "condition", "sickness", "sick", "illness",
        "disease", "what's wrong", "whats wrong", "suffering from", "problem"
    ]
    if any(w in q for w in diagnosis_words):
        if not data["appointments"]:
            return f"No diagnosis on record for {patient['name']}."
        return f"Most recent diagnosis: {data['appointments'][0]['diagnosis']}."

    # ---------- General appointment / visit fallback ----------
    appointment_words = ["appointment", "visit", "next"]
    if any(w in q for w in appointment_words):
        if not data["appointments"]:
            return f"No appointment records found for {patient['name']}."
        latest = data["appointments"][0]
        return (
            f"Last visit: {latest['visit_date']} "
            f"(diagnosis: {latest['diagnosis']}). "
            f"Next appointment: {latest['next_appointment']}."
        )

    # ---------- Fallback ----------
    return (
        "I can answer questions about allergies, medications, "
        "appointments, vitals, or diagnosis for this patient. "
        "Try asking something like 'What allergies does this patient have?'"
    )


@app.route("/ask", methods=["POST"])
def ask():
    """
    Chatbot endpoint. Expects JSON: { "patient_id": "P1001", "question": "..." }
    Returns JSON: { "answer": "..." }
    """
    payload = request.get_json(force=True)
    patient_id = payload.get("patient_id", "").strip().upper()
    question = payload.get("question", "").strip()

    if not patient_id or not question:
        return jsonify({"answer": "Please provide both a patient ID and a question."})

    answer = answer_question(patient_id, question)
    return jsonify({"answer": answer})


@app.route("/date-search", methods=["GET", "POST"])
def date_search():
    """Search appointments by an exact visit date, e.g. 2026-06-10."""
    results = None
    searched_date = None

    if request.method == "POST":
        searched_date = request.form.get("visit_date", "").strip()
        results = appointments_on_date(searched_date)

    return render_template(
        "date_search.html",
        results=results,
        searched_date=searched_date,
    )


@app.route("/upcoming")
def upcoming():
    """Show patients with an appointment in the next 30 days."""
    results = upcoming_appointments(within_days=30)
    return render_template("upcoming.html", results=results)


@app.route("/refills")
def refills():
    """Show patients whose medicine refill is due in the next 30 days."""
    results = medications_due_for_refill(within_days=30)
    return render_template("refills.html", results=results)


if __name__ == "__main__":
    app.run(debug=True)