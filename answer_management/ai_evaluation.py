
import json
import urllib.request
import urllib.error

from django.conf import settings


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

    # Gemini API URL
    url = (
        "https://generativelanguage.googleapis.com/v1beta/"
        "models/gemini-3.5-flash-lite:generateContent"
    )

    # Request data
    data = {
        "contents": [
            {
                "parts": [
                    {"text": prompt}
                ]
            }
        ],
        "generationConfig": {
            "responseMimeType": "application/json",
            "temperature": 0.2
        }
    }

    # Create API request
    request = urllib.request.Request(
        url,
        data=json.dumps(data).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "x-goog-api-key": settings.GEMINI_API_KEY
        },
        method="POST"
    )

    try:
        # Send request to Gemini
        with urllib.request.urlopen(request, timeout=30) as response:
            result = json.loads(response.read().decode("utf-8"))

        # Get AI response
        ai_text = result["candidates"][0]["content"]["parts"][0]["text"]

        ai_result = json.loads(ai_text)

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

    except urllib.error.HTTPError as e:
        error_message = e.read().decode("utf-8")
        print("Gemini API Error:", error_message)
        raise

    except (KeyError, IndexError, TypeError, ValueError) as e:
        print("AI Evaluation Error:", str(e))
        raise

    except urllib.error.URLError as e:
        print("Connection Error:", str(e))
        raise
