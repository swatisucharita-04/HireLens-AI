import json

from pathlib import Path
from collections import Counter

from ai.db_connection import get_connection
from ai.gemini_client import generate_response


# Available skill categories
CATEGORIES = [
    "Programming",
    "Database",
    "Business Intelligence",
    "Spreadsheet",
    "Data Analytics",
    "AI & Machine Learning",
    "Cloud & Tools",
    "Soft Skills",
    "Business & Domain",
    "Job Title",
    "Generic / Other"
]


# Fetch skills from MySQL
def fetch_skills():

    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            SELECT skill
            FROM skill_demand
            ORDER BY job_count DESC, skill ASC
        """)

        return [row[0] for row in cursor.fetchall()]

    finally:
        cursor.close()
        connection.close()


# Classify skills using Gemini AI
def classify_skills(skills):

    prompt = f"""
    You are HireLens AI, a job market skill
    classification assistant.

    Classify every keyword in this dataset:

    {json.dumps(skills)}

    Available categories:

    {json.dumps(CATEGORIES)}

    Rules:
    1. Classify every supplied keyword.
    2. Preserve the original keyword exactly.
    3. Do not invent additional skills.
    4. Do not confuse job titles with skills.
    5. Use only the available categories.
    6. Normalize skill names where appropriate.
    7. Use Generic / Other for unclear keywords.
    8. Return only a valid JSON array.

    Output format:

    [
        {{
            "skill": "sql",
            "normalized_skill": "SQL",
            "category": "Database"
        }}
    ]
    """

    return generate_response(prompt)


# Validate Gemini's response
def validate_response(response, skills):

    if not response:
        raise ValueError("Empty response from Gemini.")

    response = response.strip()

    # Remove Markdown code fences if present
    if response.startswith("```"):
        response = response.split("\n", 1)[1]
        response = response.rsplit("```", 1)[0]

    results = json.loads(response)

    if not isinstance(results, list):
        raise ValueError("Expected a JSON array.")

    for item in results:

        if not isinstance(item, dict):
            raise ValueError("Invalid classification record.")

        required_fields = [
            "skill",
            "normalized_skill",
            "category"
        ]

        for field in required_fields:
            if not isinstance(item.get(field), str):
                raise ValueError(f"Missing or invalid field: {field}")

        if item["category"] not in CATEGORIES:
            raise ValueError(
                f"Invalid category: {item['category']}"
            )

        if not item["normalized_skill"].strip():
            raise ValueError("Missing normalized skill.")

    returned_skills = [
        item["skill"] for item in results
    ]

    # Check missing, duplicated or invented keywords
    if Counter(returned_skills) != Counter(skills):
        raise ValueError(
            "Missing, duplicate or unexpected skills."
        )

    return results


# Save classified skills to JSON
def save_results(results):

    project_root = Path(__file__).resolve().parents[1]

    output_path = (
        project_root
        / "data"
        / "processed"
        / "ai_classified_skills.json"
    )

    output_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with open(
        output_path,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            results,
            file,
            indent=4,
            ensure_ascii=False
        )

    return output_path


# Main execution
if __name__ == "__main__":

    try:

        skills = fetch_skills()

        if not skills:
            raise ValueError("No skills found in MySQL.")

        all_results = []

        batch_size = 25

        total_batches = (
            len(skills) + batch_size - 1
        ) // batch_size

        print("=" * 50)
        print("HIRELENS AI - SKILL CLASSIFICATION")
        print("=" * 50)

        print(f"Total skills fetched: {len(skills)}")
        print(f"Total batches: {total_batches}")

        for i in range(0, len(skills), batch_size):

            batch = skills[i:i + batch_size]

            batch_number = i // batch_size + 1

            print(
                f"\nProcessing batch "
                f"{batch_number}/{total_batches}..."
            )

            response = classify_skills(batch)

            results = validate_response(
                response,
                batch
            )

            all_results.extend(results)

            print(
                f"Successfully classified "
                f"{len(results)} skills."
            )

        output_path = save_results(all_results)

        print("\n" + "=" * 50)
        print("AI CLASSIFICATION COMPLETED")
        print("=" * 50)

        print(
            f"Total skills classified: {len(all_results)}"
        )

        print(f"Results saved to: {output_path}")

        # Display category distribution
        category_counts = Counter(
            item["category"]
            for item in all_results
        )

        print("\nSkill Category Distribution:")

        for category, count in category_counts.most_common():

            print(f"{category}: {count}")

    except Exception as e:

        print(f"\nError: {e}")
        