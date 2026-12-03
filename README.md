# STAINLESS Quiz

An AI-powered quiz application that generates quizzes based on a user's chosen topic, difficulty level, and number of questions.

**Live Application:** https://stainless-quiz.vercel.app

**Backend API:** https://stainless-quiz-api.onrender.com

---

## About the Project

STAINLESS Quiz is a web application designed to make learning and self-assessment more interactive.

Users can generate quizzes on different topics, answer questions within a selected time limit, submit their answers, and review their results with explanations.

The project uses an AI API to generate quiz questions dynamically.

## Features

- AI-generated quiz questions.
- Customisable quiz topics.
- Multiple difficulty levels.
- Adjustable number of questions.
- Quiz timer.
- Interactive question navigation.
- Automatic answer evaluation.
- Results and performance feedback.
- Explanations for quiz answers.

## Technologies Used

### Frontend
- HTML5
- CSS3
- JavaScript

### Backend
- Python
- Flask
- SQLite
- OpenAI Python SDK

### AI Integration
- OpenRouter API

### Deployment
- Vercel – Frontend hosting.
- Render – Backend hosting.

## Project Structure

```text
project/
│
├── quiz/
│   ├── backend/
│   │   ├── app.py
│   │   ├── ai_quiz.py
│   │   ├── database.py
│   │   └── requirements.txt
│   │
│   └── frontend/
│       ├── index.html
│       ├── quiz.html
│       ├── result.html
│       ├── script.js
│       └── style.css
│
├── chat.py
├── expense.py
├── expense.json
├── quiz.py
├── student_grade.py
└── test.py
```

## Running STAINLESS Quiz Locally

### 1. Clone the repository

```bash
git clone https://github.com/Stainless334/project.git
```

### 2. Navigate to the backend

```bash
cd project/quiz/backend
```

### 3. Create a virtual environment

```bash
python3 -m venv .venv
```

Activate it:

**Linux/macOS**
```bash
source .venv/bin/activate
```

**Windows**
```bash
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure your API key

Create a `.env` file inside the backend directory:

```env
OP_TOKEN=your_openrouter_api_key
```

Replace the placeholder with your own OpenRouter API key.

**Important:** Never upload your `.env` file or expose your API key on GitHub.

### 6. Start the backend

```bash
python app.py
```

The Flask backend should start locally on:

```text
http://127.0.0.1:5000
```

### 7. Launch the frontend

Open the `quiz/frontend` directory and launch `index.html` using VS Code Live Server or another local static web server.

For local development, ensure the frontend API URL points to your local backend.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/health` | Checks backend status |
| POST | `/api/quiz/start` | Generates and starts a quiz |
| POST | `/api/quiz/<quiz_id>/submit` | Submits answers and evaluates results |

## Other Mini Projects

This repository also contains smaller Python projects developed while practising programming fundamentals.

| Project | Description |
|---|---|
| `chat.py` | A basic chat application. |
| `expense.py` | An expense-tracking project using JSON for data storage. |
| `quiz.py` | A basic command-line quiz application. |
| `student_grade.py` | A student grade management program. |
| `test.py` | Python practice and testing. |

## What I Learned

Working on these projects has helped me develop practical skills in:

- Python programming.
- Object-oriented programming fundamentals.
- Frontend development with HTML, CSS, and JavaScript.
- Backend development using Flask.
- REST API development.
- Working with databases.
- Integrating AI APIs into applications.
- Deploying applications using Vercel and Render.
- Using Git and GitHub for version control.

## Current Status

STAINLESS Quiz is deployed and publicly accessible.

The project is still being improved, with further enhancements and development planned.

---

**Developer:** [Stainless334](https://github.com/Stainless334)

**GitHub Repository:** https://github.com/Stainless334/project

**Live Project:** https://stainless-quiz.vercel.app
