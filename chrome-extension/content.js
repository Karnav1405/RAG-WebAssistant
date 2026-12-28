
(() => {
  // Prevent duplicate widgets if the script runs again.
  if (document.getElementById("chaidocs-ai-host")) return;

  const API_URL = "http://127.0.0.1:8000/chat";

  const host = document.createElement("div");
  host.id = "chaidocs-ai-host";
  document.body.appendChild(host);

  const shadow = host.attachShadow({ mode: "open" });

  const stylesheet = document.createElement("link");
  stylesheet.rel = "stylesheet";
  stylesheet.href = chrome.runtime.getURL("style.css");
  shadow.appendChild(stylesheet);

  const robotURL = chrome.runtime.getURL("robot.png");

  shadow.innerHTML += `
    <button class="launcher" id="launcher" aria-label="Open ChaiDocs AI">
      <img src="${robotURL}" alt="ChaiDocs AI" />
    </button>

    <section class="chat-widget hidden" id="chatWidget">
      <header class="chat-header">
        <div class="brand">
          <img src="${robotURL}" alt="" />
          <div>
            <h3>ChaiDocs AI</h3>
            <span><i></i> Your documentation assistant</span>
          </div>
        </div>
        <button class="close-btn" id="closeBtn" aria-label="Close chat">×</button>
      </header>

      <main class="messages" id="messages">
        <div class="message assistant-message">
          Hey! 👋 I'm ChaiDocs AI. Ask me anything about the ChaiCode documentation.
        </div>
      </main>

      <div class="typing hidden" id="typing">ChaiDocs AI is thinking...</div>

      <form class="chat-form" id="chatForm">
        <input
          id="messageInput"
          type="text"
          placeholder="Ask something..."
          autocomplete="off"
          required
        />
        <button type="submit" id="sendBtn" aria-label="Send message">
          ➤
        </button>
      </form>

      <footer>Powered by ChaiDocs AI</footer>
    </section>
  `;

  const launcher = shadow.getElementById("launcher");
  const chatWidget = shadow.getElementById("chatWidget");
  const closeBtn = shadow.getElementById("closeBtn");
  const chatForm = shadow.getElementById("chatForm");
  const messageInput = shadow.getElementById("messageInput");
  const messages = shadow.getElementById("messages");
  const typing = shadow.getElementById("typing");
  const sendBtn = shadow.getElementById("sendBtn");

  // Store conversation turns for follow-up questions.
  const chatHistory = [];

  launcher.addEventListener("click", () => {
    chatWidget.classList.remove("hidden");
    launcher.classList.add("hidden");
    messageInput.focus();
  });

  closeBtn.addEventListener("click", () => {
    chatWidget.classList.add("hidden");
    launcher.classList.remove("hidden");
  });

  function addMessage(text, type) {
    const message = document.createElement("div");
    message.className = `message ${type}-message`;
    message.textContent = text;
    messages.appendChild(message);
    messages.scrollTop = messages.scrollHeight;
    return message;
  }

  async function sendMessage(text) {
    addMessage(text, "user");

    messageInput.disabled = true;
    sendBtn.disabled = true;
    typing.classList.remove("hidden");

    try {
      const response = await fetch(API_URL, {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({
          message: text,
          chat_history: chatHistory.slice(-12)
        })
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "The server returned an error.");
      }

      if (!data.success || typeof data.response !== "string") {
        throw new Error("Unexpected response from the chatbot.");
      }

      addMessage(data.response, "assistant");

      chatHistory.push(
        { role: "user", content: text },
        { role: "assistant", content: data.response }
      );

      // Keep only the latest 12 messages in browser memory.
      if (chatHistory.length > 12) {
        chatHistory.splice(0, chatHistory.length - 12);
      }

    } catch (error) {
      addMessage(
        `Sorry, I couldn't connect to the chatbot. ${error.message}\n\nMake sure the FastAPI server is running.`,
        "assistant"
      );
      console.error("ChaiDocs AI error:", error);
    } finally {
      typing.classList.add("hidden");
      messageInput.disabled = false;
      sendBtn.disabled = false;
      messageInput.focus();
    }
  }

  chatForm.addEventListener("submit", async (event) => {
    event.preventDefault();

    const text = messageInput.value.trim();
    if (!text || sendBtn.disabled) return;

    messageInput.value = "";
    await sendMessage(text);
  });
})();
