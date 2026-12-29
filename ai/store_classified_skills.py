import json
from pathlib import Path

from ai.db_connection import get_connection


def load_classified_skills():

    project_root = Path(__file__).resolve().parents[1]

    file_path = (
        project_root
        / "data"
        / "processed"
        / "ai_classified_skills.json"
    )

    with open(file_path, "r", encoding="utf-8") as file:

        return json.load(file)


def store_skills(skills):

    connection = get_connection()
    cursor = connection.cursor()

    try:

        query = """
            INSERT INTO ai_skill_classification
            (skill, normalized_skill, category)
            VALUES (%s, %s, %s)

            ON DUPLICATE KEY UPDATE
                normalized_skill = %s,
                category = %s
        """

        for item in skills:

            values = (
                item["skill"],
                item["normalized_skill"],
                item["category"],
                item["normalized_skill"],
                item["category"]
            )

            cursor.execute(query, values)

        connection.commit()

        print(f"Successfully processed {len(skills)} records.")

        cursor.execute("""
            SELECT COUNT(*)
            FROM ai_skill_classification
        """)

        total = cursor.fetchone()[0]

        print(f"Total AI-classified skills in MySQL: {total}")

    except Exception:

        connection.rollback()
        raise

    finally:

        cursor.close()
        connection.close()


if __name__ == "__main__":

    try:

        skills = load_classified_skills()

        print(f"Loaded {len(skills)} AI-classified skills.")

        store_skills(skills)

    except Exception as e:

        print(f"Error: {e}")