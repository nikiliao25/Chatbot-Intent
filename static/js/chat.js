/**
 * ChatBot — Frontend Chat Logic
 * ===============================
 * Handles message sending, receiving, display, and UI interactions.
 */

const chatMessages = document.getElementById("chatMessages");
const userInput = document.getElementById("userInput");
const typingIndicator = document.getElementById("typingIndicator");
const sendBtn = document.getElementById("sendBtn");

// ---- Message Display ----

/**
 * Add a message bubble to the chat area.
 *
 * @param {string} text - The message text.
 * @param {"user"|"bot"} sender - Who sent the message.
 * @param {string} source - Match source tag ('intent', 'faq', 'fallback').
 * @param {number|null} confidence - Match confidence (0-1).
 * @param {string} matchedQuestion - The FAQ question that was matched (if any).
 */
function addMessage(text, sender, source, confidence, matchedQuestion) {
    const msgDiv = document.createElement("div");
    msgDiv.className = `message ${sender}`;

    let html = `<div class="message-content">${escapeHtml(text)}`;

    // Add source tag for bot messages
    if (sender === "bot" && source) {
        html += `<br><span class="source-tag ${source}">${source}</span>`;

        // Add confidence score if available
        if (confidence && confidence > 0) {
            html += `<span class="confidence-text">${(confidence * 100).toFixed(0)}% confidence</span>`;
        }
    }

    html += `</div>`;

    // If FAQ matched, show the matched question as a subtitle
    if (sender === "bot" && source === "faq" && matchedQuestion) {
        html += `<div style="font-size:11px; color:#64748b; margin-top:4px; padding-left:16px;">
                    Matched: "${escapeHtml(matchedQuestion)}"
                 </div>`;
    }

    msgDiv.innerHTML = html;
    chatMessages.appendChild(msgDiv);
    scrollToBottom();
}

/**
 * Escape HTML special characters to prevent XSS.
 */
function escapeHtml(text) {
    const div = document.createElement("div");
    div.textContent = text;
    return div.innerHTML;
}

/**
 * Scroll the message area to the bottom.
 */
function scrollToBottom() {
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

// ---- Typing Indicator ----

function showTyping() {
    typingIndicator.style.display = "block";
    scrollToBottom();
}

function hideTyping() {
    typingIndicator.style.display = "none";
}

// ---- Send Message ----

/**
 * Send the user's message to the chatbot API and display the response.
 */
async function sendMessage() {
    const text = userInput.value.trim();
    if (!text) return;

    // Display user message
    addMessage(text, "user");
    userInput.value = "";
    userInput.focus();

    // Show typing indicator
    showTyping();
    sendBtn.disabled = true;

    try {
        const response = await fetch("/chat", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ message: text }),
        });

        if (!response.ok) {
            throw new Error(`HTTP ${response.status}`);
        }

        const data = await response.json();

        // Simulate brief typing delay for natural feel
        const delay = 300 + Math.random() * 500;
        setTimeout(() => {
            hideTyping();
            addMessage(
                data.response,
                "bot",
                data.source,
                data.confidence,
                data.matched_question
            );
        }, delay);
    } catch (error) {
        hideTyping();
        addMessage(
            "Sorry, something went wrong. Please try again.",
            "bot",
            "error"
        );
        console.error("Chat error:", error);
    } finally {
        setTimeout(() => {
            sendBtn.disabled = false;
        }, 800);
    }
}

/**
 * Send a suggestion chip's text as a message.
 */
function sendSuggestion(el) {
    userInput.value = el.textContent;
    sendMessage();
}

// ---- Initialization ----

// Focus input on page load
userInput.focus();

// Allow Ctrl+Enter as alternative send shortcut
userInput.addEventListener("keydown", (e) => {
    if (e.key === "Enter" && !e.shiftKey) {
        e.preventDefault();
        sendMessage();
    }
});
