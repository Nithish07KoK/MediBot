from flask import Flask, render_template, request, jsonify
from chatbot import get_response
from database import create_database, book_appointment, get_appointments

app = Flask(__name__)

create_database()

booking_sessions = {}


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():

    data = request.get_json()

    message = data.get("message", "").strip()
    session_id = data.get("session_id", "default")

    if not message:
        return jsonify({"response": "Please enter a message."})

    lower_message = message.lower()

    # Reset current conversation
    if lower_message in ["cancel", "reset", "start over", "exit"]:

        booking_sessions.pop(session_id, None)

        return jsonify({
            "response":
            "Okay! 👍 The current conversation has been cancelled.\n\n"
            "How can I help you?"
        })


    # VIEW APPOINTMENTS
    if lower_message in [
        "show my appointments",
        "my appointments",
        "view appointments",
        "view my appointments"
    ]:

        booking_sessions[session_id] = {
            "step": "view_name"
        }

        return jsonify({
            "response":
            "📋 Sure! I can show your appointments.\n\n"
            "What is your name?"
        })


    # If viewing appointments
    session = booking_sessions.get(session_id, {})

    if session.get("step") == "view_name":

        patient_name = message

        appointments = get_appointments(patient_name)

        booking_sessions.pop(session_id, None)

        if not appointments:

            return jsonify({
                "response":
                f"No appointments found for {patient_name}."
            })

        response = "📋 Your appointments:\n\n"

        for appointment in appointments:

            response += (
                f"Appointment #{appointment[0]}\n"
                f"Department: {appointment[1]}\n"
                f"Doctor: {appointment[2]}\n"
                f"Date: {appointment[3]}\n"
                f"Time: {appointment[4]}\n"
                f"Status: {appointment[5]}\n\n"
            )

        return jsonify({
            "response": response
        })


    # START BOOKING
    if not session and any(
        word in lower_message
        for word in ["book", "appointment", "schedule"]
    ):

        booking_sessions[session_id] = {
            "step": "name"
        }

        return jsonify({
            "response":
            "Sure! 📅 Let's book your appointment.\n\n"
            "What is your name?"
        })


    # BOOKING FLOW
    if session:

        step = session.get("step")


        if step == "name":

            session["patient_name"] = message
            session["step"] = "department"

            return jsonify({
                "response":
                f"Nice to meet you, {message}! 👋\n\n"
                "Which department do you need?\n\n"
                "1. Cardiology\n"
                "2. General Medicine\n"
                "3. Pediatrics\n"
                "4. Dermatology"
            })


        elif step == "department":

            departments = {
                "1": "Cardiology",
                "2": "General Medicine",
                "3": "Pediatrics",
                "4": "Dermatology",
                "cardiology": "Cardiology",
                "general medicine": "General Medicine",
                "pediatrics": "Pediatrics",
                "dermatology": "Dermatology"
            }

            department = departments.get(lower_message)

            if not department:

                return jsonify({
                    "response":
                    "Please choose 1, 2, 3, or 4."
                })

            session["department"] = department
            session["step"] = "doctor"

            return jsonify({
                "response":
                f"Great! You selected {department}. 🏥\n\n"
                "Please enter the doctor's name."
            })


        elif step == "doctor":

            session["doctor"] = message
            session["step"] = "date"

            return jsonify({
                "response":
                f"Doctor selected: {message}\n\n"
                "📅 Please enter the appointment date "
                "(YYYY-MM-DD)."
            })


        elif step == "date":

            session["appointment_date"] = message
            session["step"] = "time"

            return jsonify({
                "response":
                f"Date noted: {message}\n\n"
                "⏰ What time would you like the appointment?"
            })


        elif step == "time":

            session["appointment_time"] = message

            appointment_id = book_appointment(
                session["patient_name"],
                session["department"],
                session["doctor"],
                session["appointment_date"],
                session["appointment_time"]
            )

            response = (
                "✅ Appointment booked successfully!\n\n"
                f"Appointment ID: #{appointment_id}\n"
                f"Patient: {session['patient_name']}\n"
                f"Department: {session['department']}\n"
                f"Doctor: {session['doctor']}\n"
                f"Date: {session['appointment_date']}\n"
                f"Time: {session['appointment_time']}"
            )

            booking_sessions.pop(session_id, None)

            return jsonify({
                "response": response
            })


    # NORMAL ML CHATBOT

    response = get_response(message)

    return jsonify({
        "response": response
    })


if __name__ == "__main__":

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
    )
