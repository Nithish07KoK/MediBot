from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression


training_sentences = [
    # Booking
    "I want to book an appointment",
    "I need to schedule an appointment",
    "I want to see a doctor",
    "Can I make a doctor appointment",
    "I need a medical appointment",

    # Cancellation
    "I want to cancel my appointment",
    "Cancel my appointment",
    "I need to cancel my doctor visit",
    "Please cancel my appointment",

    # View appointments
    "Show my appointments",
    "What appointments do I have",
    "View my appointments",
    "Check my appointment",

    # Hospital information
    "What are the hospital timings",
    "When does the hospital open",
    "When does the hospital close",
    "What time is the hospital open",

    # Greeting
    "Hello",
    "Hi",
    "Hey",
    "Good morning",
    "Good evening",

    # Thanks
    "Thank you",
    "Thanks",
    "Thank you very much"
]


training_labels = [
    "booking",
    "booking",
    "booking",
    "booking",
    "booking",

    "cancellation",
    "cancellation",
    "cancellation",
    "cancellation",

    "view",
    "view",
    "view",
    "view",

    "hospital_info",
    "hospital_info",
    "hospital_info",
    "hospital_info",

    "greeting",
    "greeting",
    "greeting",
    "greeting",
    "greeting",

    "thanks",
    "thanks",
    "thanks"
]


# Convert text into numerical features
vectorizer = TfidfVectorizer()

X = vectorizer.fit_transform(training_sentences)


# Create and train the ML model
model = LogisticRegression()

model.fit(X, training_labels)


def get_response(message):

    message_vector = vectorizer.transform([message])

    intent = model.predict(message_vector)[0]


    if intent == "booking":

        return (
            "Sure! 📅 I can help you book a medical appointment. "
            "Please tell me which department you need."
        )


    elif intent == "cancellation":

        return (
            "Sure. ❌ Please provide your appointment ID "
            "to continue with cancellation."
        )


    elif intent == "view":

        return (
            "I can help you view your appointments. "
            "Please provide your patient ID."
        )


    elif intent == "hospital_info":

        return (
            "🏥 Our hospital is open from 9:00 AM to 6:00 PM, "
            "Monday to Saturday."
        )


    elif intent == "greeting":

        return (
            "Hello! 👋 Welcome to MediBot. "
            "How can I help you today?"
        )


    elif intent == "thanks":

        return (
            "You're welcome! 😊"
        )


    return (
        "I'm sorry, I didn't understand that. "
        "Please try asking about appointments or hospital information."
    )
