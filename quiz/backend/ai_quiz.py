import os
import json
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()


def generate_questions(topic, level, number):

    api_key = os.getenv("OP_TOKEN")

    if not api_key:
        raise ValueError("OpenRouter API key is missing.")

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key
    )

    prompt = f"""
    Generate exactly {number} multiple-choice quiz questions
    about {topic} at the {level} difficulty level.

    Return ONLY a valid JSON array.

    Each question must contain these keys:

    - "Quest": The question text.
    - "Option": A list of exactly four answer options.
    - "Ans": The correct answer, matching one of the options.
    - "Explanation": A clear explanation of why the answer is correct.

    Example:

    [
        {{
            "Quest": "What does print() do in Python?",
            "Option": [
                "Displays output",
                "Creates a loop",
                "Defines a class",
                "Imports a module"
            ],
            "Ans": "Displays output",
            "Explanation": "The print() function displays information in the console."
        }}
    ]

    Make the explanations educational and easy to understand.
    """

    response = client.chat.completions.create(
        model="openrouter/free",
        messages=[
            {
                "role": "system",
                "content": "You generate accurate educational multiple-choice questions."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.7
    )

    content = response.choices[0].message.content

    if not content:
        raise ValueError("The AI returned an empty response.")

    content = content.strip()

    # Remove JSON markdown formatting if present.
    if content.startswith("```"):
        content = content.split("\n", 1)[1]
        content = content.rsplit("```", 1)[0].strip()

    questions = json.loads(content)

    if not isinstance(questions, list) or len(questions) != number:
        raise ValueError("The AI returned an incorrect number of questions.")

    for question in questions:
        if not all(key in question for key in
                   ["Quest", "Option", "Ans", "Explanation"]):
            raise ValueError("A question is missing required information.")

        if len(question["Option"]) != 4:
            raise ValueError("A question must have exactly four options.")

        if question["Ans"] not in question["Option"]:
            raise ValueError("The correct answer is not among the options.")

    return questions