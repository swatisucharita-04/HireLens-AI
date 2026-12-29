import json

from ai.db_connection import get_connection
from ai.gemini_client import generate_response


# Retrieve actual job market statistics
def fetch_market_summary():

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    try:

        # Job market overview
        cursor.execute("""
            SELECT
                COUNT(*) AS total_jobs,

                SUM(
                    CASE WHEN experience_min = 0
                    THEN 1 ELSE 0 END
                ) AS fresher_jobs,

                COUNT(base_salary) AS jobs_with_salary,

                ROUND(
                    COUNT(base_salary) * 100.0
                    / NULLIF(COUNT(*), 0), 2
                ) AS salary_availability_percentage,

                ROUND(
                    AVG(base_salary) / 100000, 2
                ) AS avg_salary_lpa

            FROM bengaluru_jobs
        """)

        overview = cursor.fetchone()

        # Early-career opportunities
        cursor.execute("""
            SELECT COUNT(*) AS early_career_jobs
            FROM entry_level_jobs
        """)

        overview.update(cursor.fetchone())

        # Leading skill keywords
        cursor.execute("""
            SELECT
                normalized_skill AS skill,
                category,
                job_count,
                demand_percentage
            FROM ai_skill_demand
            WHERE category NOT IN (
                'Job Title',
                'Generic / Other',
                'Unclassified'
            )
            ORDER BY job_count DESC, skill ASC
            LIMIT 10
        """)

        top_skills = cursor.fetchall()

        # Leading hiring companies
        cursor.execute("""
            SELECT
                company,
                COUNT(*) AS job_count
            FROM bengaluru_jobs
            WHERE company IS NOT NULL
              AND TRIM(company) <> ''
            GROUP BY company
            ORDER BY job_count DESC, company ASC
            LIMIT 10
        """)

        top_companies = cursor.fetchall()

        # AI skill category distribution
        cursor.execute("""
            SELECT
                category,
                COUNT(*) AS total_keywords,
                SUM(job_count) AS total_mentions
            FROM ai_skill_demand
            GROUP BY category
            ORDER BY total_mentions DESC
        """)

        skill_categories = cursor.fetchall()

        return {
            "market_overview": overview,
            "top_skills": top_skills,
            "top_companies": top_companies,
            "skill_categories": skill_categories
        }

    finally:
        cursor.close()
        connection.close()


# Generate AI-powered market insights
def generate_market_insights():

    market_data = fetch_market_summary()

    prompt = f"""
    You are HireLens AI, a professional data analyst
    specializing in job market intelligence.

    Analyze the following MySQL query results:

    {json.dumps(market_data, indent=2, default=str)}

    Generate a professional job market analysis report.

    Include:

    1. Executive summary
    2. Fresher and early-career opportunities
    3. Leading skills
    4. Hiring company analysis
    5. Salary insights
    6. AI skill category insights
    7. Recommendations for aspiring Data Analysts
    8. Data limitations

    Important rules:

    - Use only the supplied data for factual claims.
    - Never invent statistics.
    - Treat the dataset as a historical snapshot.
    - Do not claim that demand is growing or declining.
    - Distinguish facts from recommendations.
    - Skill mentions are not unique job postings.
    - Skill demand is based on early-career postings.
    - Salary information includes third-party estimates.
    - Explain the impact of missing salary data.
    - AI classification coverage is not accuracy.
    - Do not guarantee employment.

    Return a structured Markdown report.
    """

    return generate_response(prompt)


if __name__ == "__main__":

    print("=" * 55)
    print("HIRELENS AI - MARKET INTELLIGENCE")
    print("=" * 55)

    print("\nFetching MySQL market data...")

    market_data = fetch_market_summary()

    print("\nMarket Statistics:\n")

    for key, value in market_data["market_overview"].items():

        print(f"{key}: {value}")

    print("\nGenerating AI Market Insights...\n")

    insights = generate_market_insights()

    print(insights)