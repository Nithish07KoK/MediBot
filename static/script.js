const sessionId = "user_" + Math.random().toString(36).substring(2, 10);


async function sendMessage() {

    const input = document.getElementById("message");

    const message = input.value.trim();

    if (message === "") {
        return;
    }

    addMessage(message, "user");

    input.value = "";

    try {

        const response = await fetch("/chat", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                message: message,
                session_id: sessionId
            })
        });

        const data = await response.json();

        addMessage(data.response, "bot");

    } catch (error) {

        console.error(error);

        addMessage(
            "Sorry, I couldn't connect to MediBot.",
            "bot"
        );
    }
}


function addMessage(message, sender) {

    const chatBox = document.getElementById("chat-box");

    const messageDiv = document.createElement("div");

    messageDiv.className = "message " + sender;

    messageDiv.style.whiteSpace = "pre-line";

    messageDiv.textContent = message;

    chatBox.appendChild(messageDiv);

    chatBox.scrollTop = chatBox.scrollHeight;
}


function quickMessage(message) {

    document.getElementById("message").value = message;

    sendMessage();
}


document.getElementById("message").addEventListener(
    "keydown",
    function(event) {

        if (event.key === "Enter") {
            sendMessage();
        }

    }
);
