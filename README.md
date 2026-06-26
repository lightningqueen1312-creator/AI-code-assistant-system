 Industry-Oriented Generative AI Code Assistant Using Prompt Engineering

 Overview

The **Generative AI Code Assistant** is a full-stack AI-powered web application that helps developers generate, explain, debug, optimize, and convert source code using Google's Gemini API. The application demonstrates practical prompt engineering techniques and provides an interactive interface for software development tasks.

This project is designed as an industry-oriented portfolio project for students and professionals interested in Generative AI, Full Stack Development, Prompt Engineering, and Backend Development.

Features

*  Generate code from natural language prompts
*  Debug source code with explanations
*  Explain existing code line by line
*  Optimize code for performance and readability
*  Convert code between programming languages
*  Generate documentation for functions and classes
*  Prompt engineering with structured system prompts
*  User-friendly web interface
* SQLite database support for future conversation history
*  Secure API key management using environment variables



 Technologies Used

Frontend

* HTML5
* CSS3
* JavaScript

 Backend

* Python
* Flask

AI

* Google Gemini API

Database

* SQLite
* SQLAlchemy

 Additional Libraries

* python-dotenv
* markdown


 Project Structure


AI-CODE-ASSISTANT/
│
├── app.py
├── ai_engine.py
├── config.py
├── prompts.py
├── database.py
├── requirements.txt
├── README.md
├── .gitignore
├── .env
├── history.db
│
├── templates/
│   └── index.html
│
├── static/
│   ├── style.css
│   └── script.js
│
└── venv/


 Installation

 1. Clone the repository


git clone https://github.com/YOUR_USERNAME/AI-CODE-ASSISTANT.git


 2. Navigate to the project

cd AI-CODE-ASSISTANT


 3. Create a virtual environment

python -m venv venv

 4. Activate the virtual environment

Windows

venv\Scripts\activate

 5. Install dependencies

pip install flask google-generativeai python-dotenv sqlalchemy markdown

Environment Variables

6. Create a file named `.env`

GEMINI_API_KEY=YOUR_GEMINI_API_KEY

Replace `YOUR_GEMINI_API_KEY` with your own Google Gemini API key.

 Running the Application

7. Start the Flask server:

python app.py

8. Open your browser and visit:

http://127.0.0.1:5000



 Example Prompts

 Generate Code

Generate a Python program to implement Binary Search.

 Explain Code

Explain the following Python function line by line.

Debug Code

Find and fix all errors in the following Java code.

 Optimize Code

Optimize this SQL query for better performance.

 Convert Code

Convert this Java code into Python.

 Future Enhancements

* Authentication system
* Chat history
* Dark mode
* Markdown rendering
* Syntax highlighting
* Copy code button
* File upload support
* Multiple AI models
* WebSocket-based real-time streaming
* Download generated code
* Conversation memory



Learning Outcomes

* Prompt Engineering
* Generative AI Integration
* REST API Development
* Flask Web Development
* Environment Variable Management
* SQLite Database Integration
* AI-powered Software Development
* Full Stack Development



Career Relevance

This project is suitable for portfolios targeting roles such as:

* AI Engineer
* Prompt Engineer
* Full Stack Developer
* Backend Developer
* Python Developer
* Software Engineer
* Generative AI Developer


 License

This project is developed for educational and portfolio purposes.
