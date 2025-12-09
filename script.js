function sendMessage() {
    const userInput = document.getElementById("userInput").value;

    if (userInput.trim() === "") return;

    const chat = document.getElementById("chatbox");
    chat.innerHTML += `<p class="msg user">You: ${userInput}</p>`;

    fetch("http://localhost:5000/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message: userInput })
    })
    .then(res => res.json())
    .then(data => {
        chat.innerHTML += `<p class="msg bot">Bot: ${data.reply}</p>`;
        chat.scrollTop = chat.scrollHeight;
    });

    document.getElementById("userInput").value = "";
}
