import os
import json
import uuid

from flask import Flask, request, jsonify

from database import init_db, get_db_connection
from ai_quiz import generate_questions


app = Flask(__name__)

# Initialize the database
init_db()


# Allow requests from the frontend
@app.after_request
def add_cors_headers(response):
    allowed_origin = os.getenv(
        "FRONTEND_URL",
        "http://localhost:5500"
    )

    origin = request.headers.get("Origin")

    if origin == allowed_origin:
        response.headers["Access-Control-Allow-Origin"] = origin

    response.headers["Access-Control-Allow-Headers"] = (
        "Content-Type, Authorization"
    )
    response.headers["Access-Control-Allow-Methods"] = (
        "GET, POST, OPTIONS"
    )
    response.headers["Vary"] = "Origin"

    return response


@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({
        "status": "success",
        "message": "STAINLESS Quiz API is running!"
    })


@app.route("/api/quiz/start", methods=["POST"])
def start_quiz():
    data = request.get_json(silent=True) or {}

    topic = str(data.get("topic", "")).strip()
    level = str(data.get("level", "")).lower()
    
    try:
        number = int(data.get("number", 0))
        duration = int(data.get("duration_minutes", 0))
    except (TypeError, ValueError):
        return jsonify({"error": "Invalid question count or duration."}), 400

    if not topic or len(topic) > 150:
        return jsonify({"error": "Enter a valid topic."}), 400

    if level not in ["beginner", "intermediate", "advanced"]:
        return jsonify({"error": "Invalid difficulty level."}), 400

    if not 5 <= number <= 30:
        return jsonify({
            "error": "Question count must be between 5 and 30."
        }), 400

    if not 1 <= duration <= 180:
        return jsonify({
            "error": "Duration must be between 1 and 180 minutes."
        }), 400

    try:
        questions = generate_questions(topic, level, number)

        quiz_id = str(uuid.uuid4())

        with get_db_connection() as connection:
            connection.execute("""
                INSERT INTO active_quizzes (
                    id,
                    topic,
                    level,
                    total_questions,
                    duration_seconds,
                    questions_json
                )
                VALUES (?, ?, ?, ?, ?, ?)
            """, (
                quiz_id,
                topic,
                level,
                number,
                duration * 60,
                json.dumps(questions)
            ))

            connection.commit()

        # Do not send answers or explanations yet.
        public_questions = [
            {
                "Quest": question["Quest"],
                "Option": question["Option"]
            }
            for question in questions
        ]

        return jsonify({
            "quiz_id": quiz_id,
            "topic": topic,
            "level": level,
            "total_questions": number,
            "duration_seconds": duration * 60,
            "questions": public_questions
        }), 201

    except Exception:
        app.logger.exception("Quiz generation failed.")
        return jsonify({
            "error": "Unable to generate the quiz. Please try again."
        }), 502


@app.route("/api/quiz/<quiz_id>/submit", methods=["POST"])
def submit_quiz(quiz_id):
    data = request.get_json(silent=True) or {}
    answers = data.get("answers")

    if not isinstance(answers, dict):
        return jsonify({"error": "Invalid answers submitted."}), 400

    with get_db_connection() as connection:
        quiz = connection.execute(
            "SELECT * FROM active_quizzes WHERE id = ?",
            (quiz_id,)
        ).fetchone()

        if quiz is None:
            return jsonify({
                "error": "Quiz not found or already submitted."
            }), 404

        questions = json.loads(quiz["questions_json"])

        score = 0
        corrections = []

        for index, question in enumerate(questions):
            selected_answer = answers.get(str(index))

            if selected_answer is not None:
                if selected_answer not in question["Option"]:
                    return jsonify({
                        "error": "An invalid answer was submitted."
                    }), 400

            correct_answer = question["Ans"]
            is_correct = selected_answer == correct_answer

            if is_correct:
                score += 1

            corrections.append({
                "Quest": question["Quest"],
                "Option": question["Option"],
                "selected_answer": selected_answer,
                "correct_answer": correct_answer,
                "is_correct": is_correct,
                "Explanation": question["Explanation"]
            })

        total = len(questions)
        percentage = round((score / total) * 100, 2)

        if percentage >= 90:
            remark = "Excellent! 🌟"
        elif percentage >= 70:
            remark = "Good job! 👍"
        elif percentage >= 50:
            remark = "Keep practicing 💪"
        else:
            remark = "Study more 📚"

        # Remove the active quiz after successful submission.
        connection.execute(
            "DELETE FROM active_quizzes WHERE id = ?",
            (quiz_id,)
        )

        connection.commit()

    return jsonify({
        "score": score,
        "total_questions": total,
        "percentage": percentage,
        "remark": remark,
        "corrections": corrections
    })


if __name__ == "__main__":
    app.run(debug=True)