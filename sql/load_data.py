import pandas as pd
from pathlib import Path
from db_connection import engine

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "cleaned"

datasets = {
    "jobs_cleaned": "jobs_cleaned.csv",
    "bengaluru_jobs": "bengaluru_jobs.csv",
    "entry_level_jobs": "entry_level_jobs.csv",
    "job_skills": "job_skills.csv",
    "skill_demand": "skill_demand.csv",
    "skill_combinations": "skill_combinations.csv"
}

for table_name, file_name in datasets.items():

    df = pd.read_csv(DATA_DIR / file_name)

    if table_name == "entry_level_jobs":
        df["job_id"] = df.index + 1

    df.to_sql(
        name=table_name,
        con=engine,
        if_exists="replace",
        index=False
    )

    print(f"{table_name}: {len(df)} rows loaded")

print("\nAll datasets imported successfully!")