import os
from google import genai
from dotenv import load_dotenv

load_dotenv(override=True)


def get_client():
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("Gemini API key is missing.")

    return genai.Client(api_key=api_key)


def generate_response(prompt):
    client = get_client()

    response = client.models.generate_content(
        model=os.getenv("GEMINI_MODEL", "gemini-2.5-flash"),
        contents=prompt
    )

    return response.text


if __name__ == "__main__":

    prompt = """
    You are HireLens AI, a career intelligence assistant.

    Explain why SQL, Python, Excel and Power BI
    are important for a fresher Data Analyst.

    Answer in four short bullet points.
    """

    print("\nHireLens AI Response:\n")
    print(generate_response(prompt))