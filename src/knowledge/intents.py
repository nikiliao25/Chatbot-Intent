"""
Intent Definitions
===================
Each intent has a name, a list of trigger patterns, and a pool
of possible responses. The intent matcher checks user input against
these patterns to handle greetings, small talk, and common exchanges.

To add a new intent, simply add a new key to the INTENTS dict with
'patterns' and 'responses' lists.
"""

INTENTS = {
    # ------------------------------------------------------------------
    # Greetings
    # ------------------------------------------------------------------
    "greeting": {
        "patterns": [
            "hello", "hi", "hey", "howdy", "good morning",
            "good afternoon", "good evening", "what's up", "sup",
            "yo", "hiya", "greetings", "hi there", "hey there",
            "what's going on", "morning",
        ],
        "responses": [
            "Hello! How can I help you today?",
            "Hi there! What can I do for you?",
            "Hey! Nice to see you. What's on your mind?",
            "Greetings! How may I assist you?",
            "Hello! Ask me anything about tech, programming, or AI.",
        ],
    },

    # ------------------------------------------------------------------
    # Farewells
    # ------------------------------------------------------------------
    "farewell": {
        "patterns": [
            "bye", "goodbye", "see you", "see ya", "later",
            "take care", "good night", "farewell", "have a good day",
            "gotta go", "talk to you later", "catch you later",
            "peace out", "im leaving", "heading out",
        ],
        "responses": [
            "Goodbye! Have a great day!",
            "See you later! Take care!",
            "Bye! Feel free to come back anytime.",
            "Farewell! It was nice chatting with you.",
            "Take care! I'll be here if you need me.",
        ],
    },

    # ------------------------------------------------------------------
    # Thanks
    # ------------------------------------------------------------------
    "thanks": {
        "patterns": [
            "thanks", "thank you", "thx", "appreciate it",
            "thanks a lot", "thank you so much", "much appreciated",
            "ty", "thanks mate", "cheers",
        ],
        "responses": [
            "You're welcome!",
            "Happy to help!",
            "Anytime! Let me know if you need anything else.",
            "Glad I could help!",
            "No problem at all!",
        ],
    },

    # ------------------------------------------------------------------
    # How are you
    # ------------------------------------------------------------------
    "how_are_you": {
        "patterns": [
            "how are you", "how's it going", "how do you do",
            "how have you been", "you doing okay",
            "are you okay", "how are things", "how you doing",
        ],
        "responses": [
            "I'm doing great, thanks for asking! How can I help you?",
            "I'm just a chatbot, but I'm here and ready to help!",
            "All good on my end! What can I do for you today?",
            "I'm running smoothly! What would you like to know?",
        ],
    },

    # ------------------------------------------------------------------
    # Bot identity
    # ------------------------------------------------------------------
    "identity": {
        "patterns": [
            "what is your name", "who are you", "what should i call you",
            "do you have a name", "what are you called", "tell me your name",
            "whats your name", "who made you", "what are you",
        ],
        "responses": [
            "I'm ChatBot, your friendly AI assistant!",
            "You can call me ChatBot. How can I help?",
            "I'm ChatBot — here to answer your questions!",
            "I'm ChatBot, built with Python, TF-IDF, and Flask!",
        ],
    },

    # ------------------------------------------------------------------
    # Capabilities
    # ------------------------------------------------------------------
    "capabilities": {
        "patterns": [
            "what can you do", "how can you help", "what do you know",
            "what are your capabilities", "help me", "what are you good at",
            "what should i ask you", "what topics do you cover",
        ],
        "responses": [
            "I can help with FAQs, answer general questions, and have a friendly "
            "chat! Try asking me about Python, machine learning, or general knowledge.",
            "I'm good at answering questions about programming, AI, web development, "
            "and tech topics. Ask me anything!",
            "I can answer FAQs, tell jokes, and chat about tech. "
            "Try asking 'What is machine learning?' or 'Tell me a joke!'",
        ],
    },

    # ------------------------------------------------------------------
    # Jokes
    # ------------------------------------------------------------------
    "joke": {
        "patterns": [
            "tell me a joke", "make me laugh", "say something funny",
            "do you know any jokes", "joke please", "humor me",
            "got any jokes", "tell a joke", "know any good jokes",
        ],
        "responses": [
            "Why do programmers prefer dark mode? Because light attracts bugs! 🐛",
            "Why did the Python programmer not respond? Because they were in a deadlock! 🐍",
            "What's a computer's favorite snack? Microchips! 💻",
            "Why do Java developers wear glasses? Because they can't C#! 😄",
            "There are 10 types of people in the world: those who understand binary and those who don't.",
            "A SQL query walks into a bar, sees two tables, and asks... 'Can I join you?'",
            "!false — It's funny because it's true.",
        ],
    },

    # ------------------------------------------------------------------
    # Agreement / Positive feedback
    # ------------------------------------------------------------------
    "positive_feedback": {
        "patterns": [
            "that's great", "awesome", "perfect", "nice", "cool",
            "good answer", "well done", "excellent", "amazing",
            "that's helpful", "very good", "love it",
        ],
        "responses": [
            "Glad you liked it! Want to know anything else?",
            "Thanks! I'm here if you have more questions.",
            "Awesome! What else can I help with?",
            "Happy to hear that! Keep the questions coming.",
        ],
    },

    # ------------------------------------------------------------------
    # Negative feedback
    # ------------------------------------------------------------------
    "negative_feedback": {
        "patterns": [
            "that's wrong", "bad answer", "not helpful",
            "you're wrong", "that doesn't help", "incorrect",
            "nope", "that's not right", "useless",
        ],
        "responses": [
            "I'm sorry about that! Could you rephrase your question so I can try again?",
            "Apologies — I'm still learning. Can you ask it differently?",
            "Sorry I couldn't help. Try asking in a different way and I'll do my best!",
            "I appreciate the feedback! Let me try to help with something else.",
        ],
    },
}
