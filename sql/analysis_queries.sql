-- Q16. What is the average base salary across Bengaluru postings?
SELECT
    COUNT(*) AS total_jobs,
    COUNT(base_salary) AS jobs_with_salary,
    ROUND(AVG(base_salary) / 100000, 2) AS avg_salary_lpa
FROM bengaluru_jobs;


-- Q17. What percentage of jobs have salary information?
SELECT
    COUNT(*) AS total_jobs,
    COUNT(base_salary) AS jobs_with_salary,
    COUNT(*) - COUNT(base_salary) AS jobs_without_salary,
    ROUND(
        100.0 * COUNT(base_salary) /
        NULLIF(COUNT(*), 0),
        2
    ) AS salary_availability_percentage
FROM bengaluru_jobs;


-- Q18. How many keywords were classified using AI?
SELECT
    COUNT(*) AS total_classified_keywords,
    COUNT(DISTINCT category) AS total_categories
FROM ai_skill_classification;


-- Q19. What is the AI skill category distribution?
SELECT
    category,
    COUNT(*) AS total_keywords
FROM ai_skill_classification
GROUP BY category
ORDER BY total_keywords DESC;


-- Q20. Which categories have the most keyword mentions?
SELECT
    category,
    COUNT(DISTINCT skill) AS total_keywords,
    SUM(job_count) AS total_mentions
FROM ai_skill_demand
GROUP BY category
ORDER BY total_mentions DESC;


-- Q21. What are the top 10 AI-classified skills?
-- Exclude job titles, generic keywords and unclassified keywords.
SELECT
    normalized_skill,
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
LIMIT 10;


-- Q22. What percentage of market keywords are classified?
SELECT
    COUNT(*) AS total_keywords,

    SUM(
        CASE
            WHEN category <> 'Unclassified'
            THEN 1
            ELSE 0
        END
    ) AS classified_keywords,

    SUM(
        CASE
            WHEN category = 'Unclassified'
            THEN 1
            ELSE 0
        END
    ) AS unclassified_keywords,

    ROUND(
        100.0 * SUM(
            CASE
                WHEN category <> 'Unclassified'
                THEN 1
                ELSE 0
            END
        ) / NULLIF(COUNT(*), 0),
        2
    ) AS classification_coverage_percentage

FROM ai_skill_demand;


-- Q23. What are the identified personal priority skill gaps?
SELECT
    normalized_skill,
    category,
    job_count,
    demand_percentage
FROM ai_skill_demand
WHERE LOWER(skill) IN (
    'python',
    'automation',
    'data modeling'
)
ORDER BY job_count DESC;