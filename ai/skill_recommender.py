import json

from ai.db_connection import get_connection
from ai.gemini_client import generate_response


# Personal skill profile
MY_SKILLS = {
    "sql": "Intermediate",
    "python": "Beginner",
    "excel": "Intermediate",
    "power bi": "Intermediate",
    "mysql": "Intermediate",
    "tableau": "Not assessed",
    "statistics": "Beginner",
    "data analysis": "Intermediate",
    "data visualization": "Intermediate",
    "data modeling": "Beginner",
    "data mining": "Not assessed",
    "automation": "Beginner"
}


# Fetch actual market demand
def fetch_market_skills():

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    try:

        cursor.execute("""
            SELECT
                skill,
                normalized_skill,
                category,
                job_count,
                demand_percentage
            FROM ai_skill_demand
            ORDER BY job_count DESC
        """)

        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()


# Identify assessed beginner-level skill gaps
def identify_skill_gaps(profile):

    market_skills = fetch_market_skills()

    skill_gaps = []

    for row in market_skills:

        skill = row["skill"].strip().lower()

        proficiency = profile.get(
            skill,
            "Not assessed"
        )

        if proficiency == "Beginner":

            skill_gaps.append({
                "skill": row["normalized_skill"],
                "category": row["category"],
                "job_count": int(row["job_count"]),
                "demand_percentage": float(
                    row["demand_percentage"]
                ),
                "proficiency": proficiency
            })

    return skill_gaps


# Generate a personalized learning roadmap
def recommend_skills(profile, days=30):

    skill_gaps = identify_skill_gaps(profile)

    if not skill_gaps:
        return "No assessed beginner skills matched the dataset."

    prompt = f"""
    You are HireLens AI, a career intelligence assistant.

    Career goal:
    Entry-level Data Analyst with AI skills.

    Personal skill profile:
    {json.dumps(profile, indent=2)}

    Skill gaps supported by our Bengaluru early-career
    job posting dataset:
    {json.dumps(skill_gaps, indent=2)}

    Generate a personalized {days}-day learning roadmap.

    Include:
    1. Prioritized skills and reasons.
    2. Specific topics to learn.
    3. Weekly learning objectives.
    4. Practical mini-projects.
    5. Interview preparation topics.
    6. Expected learning outcomes.

    Rules:
    - Use the supplied market data for demand claims.
    - Do not invent job counts or percentages.
    - Do not treat unassessed skills as missing skills.
    - Prioritize beginner skills by observed demand.
    - Make recommendations realistic for a fresher.
    - Distinguish recommendations from measured facts.
    - Do not guarantee a job.
    """

    return generate_response(prompt)


if __name__ == "__main__":

    print("=" * 55)
    print("HIRELENS AI - PERSONALIZED SKILL RECOMMENDER")
    print("=" * 55)

    gaps = identify_skill_gaps(MY_SKILLS)

    print("\nIdentified Skill Gaps:\n")

    for item in gaps:

        print(
            f"{item['skill']} | "
            f"{item['job_count']} postings | "
            f"{item['demand_percentage']}%"
        )

    print("\nGenerating personalized learning roadmap...\n")

    roadmap = recommend_skills(MY_SKILLS, days=30)

    print(roadmap)