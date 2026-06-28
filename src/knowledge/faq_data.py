"""
FAQ Knowledge Base
===================
Question-answer pairs that are matched via TF-IDF + cosine similarity.
The user's input is vectorized and compared against these questions
to find the closest match.

To add new entries, simply append a dict with 'question' and 'answer' keys.
The TF-IDF index is rebuilt automatically on startup.
"""

FAQ_DATABASE = [
    # ------------------------------------------------------------------
    # Programming Languages
    # ------------------------------------------------------------------
    {
        "question": "What is Python?",
        "answer": (
            "Python is a high-level, interpreted programming language known for its "
            "simple syntax and versatility. It's widely used in web development, "
            "data science, AI, automation, and more. Created by Guido van Rossum "
            "and first released in 1991."
        ),
    },
    {
        "question": "What is JavaScript?",
        "answer": (
            "JavaScript is a dynamic programming language primarily used for web "
            "development. It runs in browsers and (via Node.js) on servers. It's "
            "essential for creating interactive websites and is one of the three "
            "core technologies of the web alongside HTML and CSS."
        ),
    },
    {
        "question": "What is Java?",
        "answer": (
            "Java is a class-based, object-oriented programming language designed "
            "to be platform-independent ('write once, run anywhere'). It's widely "
            "used for enterprise applications, Android development, and large-scale "
            "backend systems."
        ),
    },

    # ------------------------------------------------------------------
    # Web Technologies
    # ------------------------------------------------------------------
    {
        "question": "What is HTML?",
        "answer": (
            "HTML (HyperText Markup Language) is the standard markup language for "
            "creating web pages. It describes the structure of a web page using "
            "elements like headings, paragraphs, links, images, and forms."
        ),
    },
    {
        "question": "What is CSS?",
        "answer": (
            "CSS (Cascading Style Sheets) is used to style and layout web pages. "
            "It controls colors, fonts, spacing, positioning, and responsive design, "
            "separating presentation from HTML content."
        ),
    },
    {
        "question": "What is Flask?",
        "answer": (
            "Flask is a lightweight Python web framework. It's designed to be simple "
            "and easy to use, making it great for building web applications, REST APIs, "
            "and microservices. It follows the WSGI standard and uses Jinja2 templates."
        ),
    },
    {
        "question": "What is an API?",
        "answer": (
            "An API (Application Programming Interface) is a set of protocols and tools "
            "that allows different software applications to communicate with each other. "
            "APIs define the methods and data formats for requesting and exchanging "
            "information. Common types include REST, GraphQL, and WebSocket APIs."
        ),
    },
    {
        "question": "What is REST?",
        "answer": (
            "REST (Representational State Transfer) is an architectural style for "
            "designing web APIs. RESTful APIs use HTTP methods (GET, POST, PUT, DELETE) "
            "to perform operations on resources identified by URLs. It's the most "
            "common API design pattern on the modern web."
        ),
    },

    # ------------------------------------------------------------------
    # AI & Machine Learning
    # ------------------------------------------------------------------
    {
        "question": "What is machine learning?",
        "answer": (
            "Machine learning is a subset of artificial intelligence where systems "
            "learn from data to improve their performance without being explicitly "
            "programmed. Common approaches include supervised learning (labeled data), "
            "unsupervised learning (patterns in unlabeled data), and reinforcement "
            "learning (trial and error with rewards)."
        ),
    },
    {
        "question": "What is deep learning?",
        "answer": (
            "Deep learning is a subset of machine learning that uses neural networks "
            "with many layers (hence 'deep') to learn complex patterns in data. "
            "It powers applications like image recognition, natural language processing, "
            "speech recognition, and autonomous vehicles."
        ),
    },
    {
        "question": "What is natural language processing?",
        "answer": (
            "Natural Language Processing (NLP) is a field of AI that focuses on the "
            "interaction between computers and human language. It enables machines to "
            "read, understand, and generate text — used in chatbots, translation, "
            "sentiment analysis, and search engines."
        ),
    },
    {
        "question": "What is a neural network?",
        "answer": (
            "A neural network is a computing system inspired by biological neural "
            "networks. It consists of layers of interconnected nodes (neurons) that "
            "process data by passing signals through weighted connections. Neural "
            "networks are the foundation of deep learning."
        ),
    },
    {
        "question": "What is TF-IDF?",
        "answer": (
            "TF-IDF stands for Term Frequency-Inverse Document Frequency. It's a "
            "numerical statistic that reflects how important a word is to a document "
            "in a collection. Words that appear frequently in one document but rarely "
            "across all documents get higher scores. It's commonly used in information "
            "retrieval and text mining."
        ),
    },
    {
        "question": "What is cosine similarity?",
        "answer": (
            "Cosine similarity measures the cosine of the angle between two vectors. "
            "In NLP, it's used to determine how similar two text documents are, "
            "regardless of their length. A value of 1 means identical direction, "
            "0 means orthogonal (no similarity), and -1 means opposite."
        ),
    },

    # ------------------------------------------------------------------
    # Data Science & Tools
    # ------------------------------------------------------------------
    {
        "question": "What is data science?",
        "answer": (
            "Data science is an interdisciplinary field that uses scientific methods, "
            "algorithms, and systems to extract knowledge and insights from structured "
            "and unstructured data. It combines statistics, programming, and domain "
            "expertise to solve complex problems."
        ),
    },
    {
        "question": "What is Git?",
        "answer": (
            "Git is a distributed version control system used to track changes in "
            "source code during software development. It enables collaboration, "
            "branching, merging, and maintaining a complete history of a project. "
            "GitHub and GitLab are popular platforms built around Git."
        ),
    },
    {
        "question": "What is Docker?",
        "answer": (
            "Docker is a platform for building, shipping, and running applications "
            "in containers. Containers package an application with all its dependencies, "
            "ensuring it runs consistently across different environments. It's widely "
            "used in DevOps and microservices architectures."
        ),
    },
    {
        "question": "What is SQL?",
        "answer": (
            "SQL (Structured Query Language) is the standard language for managing "
            "and querying relational databases. It's used to create, read, update, "
            "and delete data (CRUD operations). Popular SQL databases include "
            "PostgreSQL, MySQL, and SQLite."
        ),
    },

    # ------------------------------------------------------------------
    # General CS Concepts
    # ------------------------------------------------------------------
    {
        "question": "What is an algorithm?",
        "answer": (
            "An algorithm is a step-by-step procedure for solving a problem or "
            "accomplishing a task. In computer science, algorithms are the building "
            "blocks of programs — examples include sorting (quicksort, mergesort), "
            "searching (binary search), and graph traversal (BFS, DFS)."
        ),
    },
    {
        "question": "What is object-oriented programming?",
        "answer": (
            "Object-Oriented Programming (OOP) is a paradigm based on the concept "
            "of 'objects' that contain data (attributes) and code (methods). Key "
            "principles include encapsulation, inheritance, polymorphism, and "
            "abstraction. Languages like Python, Java, and C++ support OOP."
        ),
    },
    {
        "question": "What is a database?",
        "answer": (
            "A database is an organized collection of structured data stored "
            "electronically. Databases are managed by Database Management Systems "
            "(DBMS). Common types include relational databases (SQL), document "
            "databases (MongoDB), and key-value stores (Redis)."
        ),
    },
    {
        "question": "How do I learn programming?",
        "answer": (
            "Start with a beginner-friendly language like Python, follow online "
            "tutorials (freeCodeCamp, Codecademy, CS50), practice with small projects, "
            "and gradually tackle more complex problems. Build things you're interested "
            "in, read other people's code, and don't be afraid to make mistakes — "
            "consistency is the most important factor!"
        ),
    },
    {
        "question": "What is version control?",
        "answer": (
            "Version control is a system that tracks changes to files over time, "
            "allowing you to recall specific versions, collaborate with others, "
            "and maintain a history of your project. Git is the most widely used "
            "version control system today."
        ),
    },
    {
        "question": "What is cloud computing?",
        "answer": (
            "Cloud computing delivers computing services — servers, storage, "
            "databases, networking, software — over the internet. Major providers "
            "include AWS (Amazon), Azure (Microsoft), and GCP (Google). It allows "
            "businesses to scale without managing physical hardware."
        ),
    },
]
