import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text, URL

load_dotenv()

url = URL.create(
    drivername="mysql+pymysql",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT", "3306")),
    database=os.getenv("DB_NAME")
)

engine = create_engine(url)

if __name__ == "__main__":
    with engine.connect() as connection:
        connection.execute(text("SELECT 1"))
        print("MySQL connected successfully!")