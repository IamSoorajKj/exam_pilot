
import json

from google import genai
from django.conf import settings


# Initialize Gemini client
client = genai.Client(
    api_key=settings.GEMINI_API_KEY
)


def evaluate_answer(answer_obj):

    question = answer_obj.question

    # Prepare the prompt
    prompt = f"""
    Evaluate the student's answer based on the question
    and expected answer.

    Question: {question.title}

    Expected Answer: {question.expected_answer}

    Student Answer: {answer_obj.answer}

    Maximum Marks: {question.max_marks}

    Instructions:
    - Compare concepts and meaning, not exact words.
    - Give partial marks when appropriate.
    - Give zero marks for incorrect or irrelevant answers.
    - Never exceed maximum marks.
    - Do not require exact wording if the concept is correct.

    Return only JSON in this format:
    {{
        "mark": 8,
        "remark": "Good answer."
    }}
    """

    try:
        # Send request to Gemini using GenAI SDK
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt,
            config={
                "response_mime_type": "application/json",
                "temperature": 0.2
            }
        )

        # Get AI response
        ai_result = json.loads(response.text)

        # Extract marks and remark
        mark = float(ai_result["mark"])
        remark = str(ai_result["remark"])

        # Validate marks
        if not 0 <= mark <= float(question.max_marks):
            raise ValueError("AI returned invalid marks.")

        return {
            "mark": mark,
            "remark": remark
        }

    except (KeyError, TypeError, ValueError) as e:
        print("AI Evaluation Error:", str(e))
        raise

    except Exception as e:
        print("Gemini API Error:", str(e))
        raise
