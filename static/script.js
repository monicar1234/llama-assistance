document.addEventListener("DOMContentLoaded", function () {
    const inputField = document.getElementById("user-input");
    const sendBtn = document.getElementById("send-btn");
    const chatBox = document.getElementById("chat-box");

    function addMessage(sender, text) {
        const msg = document.createElement("div");
        msg.classList.add("message", sender);
        msg.innerText = text;
        chatBox.appendChild(msg);
        chatBox.scrollTop = chatBox.scrollHeight;
    }

    async function sendMessage() {
        const message = inputField.value.trim();
        if (!message) return;

        addMessage("user", message);
        inputField.value = "";

        try {
            const response = await fetch("/ask", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ message: message })
            });

            const data = await response.json();
            addMessage("bot", data.response);

        } catch (error) {
            addMessage("bot", "Error: Could not reach the server.");
        }
    }

    sendBtn.addEventListener("click", sendMessage);

    inputField.addEventListener("keypress", function (e) {
        if (e.key === "Enter") sendMessage();
    });
});
