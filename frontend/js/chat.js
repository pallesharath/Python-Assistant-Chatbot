console.log("chat.js loaded");
document.addEventListener("DOMContentLoaded", function () {

    let userId = "user1";
    let isLoading = false;

    async function sendMessage(event) {
        // if (isLoading) return;

        const input = document.getElementById("userInput");
        const message = input.value.trim();
        if (!message) return;

        addUserMessage(message);
        input.value = "";

        isLoading = true;
        const loadingDiv = addBotMessage("⏳ Thinking...");

        try {
            const response = await fetch("http://127.0.0.1:8000/chat", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    user_id: userId,
                    message: message
                })
            });

            if (!response.ok) {
                throw new Error("Server error");
            }

            const data = await response.json();
            loadingDiv.innerText = data.response;

        } catch (error) {
            console.error("Error:", error);
            loadingDiv.innerText = "⚠️ Server not responding.";
        }

        isLoading = false;
    }

    function addUserMessage(text) {
        const chat = document.getElementById("chatMessages");
        const div = document.createElement("div");
        div.className = "user-message";
        div.innerText = text;
        chat.appendChild(div);
        chat.scrollTop = chat.scrollHeight;
    }

    function addBotMessage(text) {
        const chat = document.getElementById("chatMessages");
        const div = document.createElement("div");
        div.className = "bot-message";
        div.innerText = text;
        chat.appendChild(div);
        chat.scrollTop = chat.scrollHeight;
        return div;
    }

    window.useSuggestion = function(element) {
        const text = element.innerText;
        document.getElementById("userInput").value = text;
        sendMessage();
    }

    window.startNewChat = function() {
        const chat = document.getElementById("chatMessages");
        chat.innerHTML = `
            <div class="bot-message">
                Hello 👋 I am your Python Assistant.
            </div>
        `;
    }

    document.getElementById("userInput").addEventListener("keydown", function(e) {
        if (e.key === "Enter") {
            e.preventDefault();
            sendMessage();
        }
    });

    window.sendMessage = sendMessage;
});