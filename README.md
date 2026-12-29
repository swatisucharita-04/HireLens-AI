<div align="center">

<img src="assets/hirelens_logo.png" width="110" alt="HireLens AI Logo">

# HireLens AI

### AI-Powered Job Market & Career Intelligence Platform

**Transforming Job Market Data into Actionable Career Insights**

![Python](https://img.shields.io/badge/Python-3.10-3776AB?logo=python&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-8.0-4479A1?logo=mysql&logoColor=white)
![Power BI](https://img.shields.io/badge/Power%20BI-Analytics-F2C811?logo=powerbi&logoColor=black)
![Gemini](https://img.shields.io/badge/Google-Gemini%20AI-4285F4?logo=google&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-Web%20App-FF4B4B?logo=streamlit&logoColor=white)
![Status](https://img.shields.io/badge/Status-Functional%20MVP-success)

</div>

---

## Project Overview

HireLens AI is an end-to-end job market analytics and
AI-powered career intelligence platform designed to
help aspiring Data Analysts understand employment
opportunities, market skill demand, salary patterns,
and personal skill gaps in Bengaluru.

The platform combines Python-based data preprocessing,
MySQL analytics, interactive Power BI dashboards,
Google Gemini-powered intelligence, and a Streamlit
web application.

Unlike traditional static dashboards, HireLens AI
allows users to interact with analyzed market data
through natural language questions and generate
personalized learning recommendations.

---

## Business Problem

Fresh graduates and early-career professionals often
struggle to understand:

- Which skills employers are looking for
- Which companies hire early-career professionals
- What salary ranges are represented in job listings
- How their current skills compare with market demand
- Which skills they should prioritize learning

HireLens AI addresses these challenges by transforming
job posting data into measurable insights and
AI-assisted career recommendations.

---

## Project Objectives

- Analyze Bengaluru job market opportunities.
- Identify fresher and early-career job postings.
- Analyze salary patterns and data availability.
- Identify high-demand market skills.
- Classify skill keywords using Generative AI.
- Compare market demand with personal proficiency.
- Generate personalized learning roadmaps.
- Provide an interactive AI career assistant.

---

## Dataset Overview

| Metric | Value |
|---|---:|
| Total Bengaluru job postings | 421 |
| Early-career job postings | 150 |
| Fresher job postings | 19 |
| Fresher job percentage | 4.51% |
| Jobs with salary information | 87 |
| Salary availability | 20.67% |
| Average available base salary | ₹6.60 LPA |
| Extracted early-career keywords | 169 |
| AI-classified categories | 11 |
| AI classification coverage | 100% |

The dataset represents a historical snapshot of Bengaluru
job postings, including multi-location postings.

Early-career postings are identified using the
minimum experience requirement of 0–2 years.

Salary information includes available estimates and
should not be interpreted as a comprehensive
Bengaluru market salary benchmark.

---

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Data preprocessing and AI integration |
| Pandas | Data cleaning and transformation |
| NumPy | Numerical analysis |
| MySQL | Database management |
| SQL | Analytical queries |
| Power BI | Interactive dashboards |
| DAX | Measures and calculated fields |
| Google Gemini API | Generative AI intelligence |
| Streamlit | Interactive web application |
| Git & GitHub | Version control |

---

## System Architecture

```mermaid
flowchart TD

    A[Raw Job Posting Dataset] --> B[Python Data Preprocessing]

    B --> C[Cleaned Bengaluru Dataset]

    C --> D[(MySQL Database)]

    D --> E[SQL Analytical Queries]

    E --> F[Power BI Dashboards]

    D --> G[AI Skill Classification]

    G --> H[Google Gemini API]

    H --> I[Classified Skill Keywords]

    I --> D

    D --> J[Career Intelligence Modules]

    J --> K[Personalized Skill Recommender]

    J --> L[AI Market Insights]

    J --> M[AI Career Assistant]

    K --> N[Streamlit Application]

    L --> N

    M --> N

    N --> O[Interactive Career Insights]

    N --> P[Downloadable AI Reports]
```

---

## Data Analytics Workflow

### 1. Data Collection

- Imported job posting data.
- Selected Bengaluru-related postings.
- Identified relevant attributes including job title,
  company, experience, salary and skills.

### 2. Data Preprocessing

- Cleaned missing and inconsistent values.
- Standardized job-related attributes.
- Processed experience and salary information.
- Identified early-career opportunities.
- Extracted market skill keywords.

### 3. Database Management

The MySQL database stores processed job market
data and AI-generated classification results.

Database objects include:

- bengaluru_jobs
- entry_level_jobs
- job_skills
- skill_demand
- skill_combinations
- ai_skill_classification
- ai_skill_demand

### 4. SQL Analytics

Implemented 23 analytical SQL queries covering:

- Job market statistics
- Experience distribution
- Hiring company analysis
- Skill demand percentages
- Salary statistics
- Skill combinations
- AI category analysis
- Personal learning priorities

SQL techniques include:

- Aggregate functions
- CASE expressions
- Joins
- Subqueries
- GROUP BY and HAVING
- Common Table Expressions
- DENSE_RANK window functions
- SQL views

---

## Power BI Dashboards

### 1. Job Market Overview

Analyzes job opportunities, leading hiring companies,
skill demand and experience distribution.

![Job Market Overview](screenshots/job_market_overview.png)

### 2. Salary Analysis

Explores available compensation information,
salary ranges and experience-based salary patterns.

![Salary Analysis](screenshots/salary_analysis.png)

### 3. Personal Skill Gap Analysis

Compares market skill demand against personal
proficiency levels and learning priorities.

![Personal Skill Gap Analysis](screenshots/skill_gap_analysis.png)

### 4. AI Skill Intelligence

Visualizes AI-classified keywords and their
distribution across market categories.

![AI Skill Intelligence](screenshots/ai_skill_intelligence.png)

### Dashboard Files

- [Power BI Report](dashboard/Bengaluru_Job_Market_Analysis.pbix)
- [Dashboard PDF](dashboard/Bengaluru_Job_Market_Analysis.pdf)

---

## AI-Powered Features

### AI Skill Classification

Google Gemini classifies extracted market keywords
into 11 categories:

1. Programming
2. Database
3. Business Intelligence
4. Spreadsheet
5. Data Analytics
6. AI & Machine Learning
7. Cloud & Tools
8. Soft Skills
9. Business & Domain
10. Job Title
11. Generic / Other

AI classification helps distinguish technical skills
from job titles and less informative keywords.

A total of 169 keywords were assigned categories.

Classification coverage measures assignment
completeness, not classification accuracy.

### Personalized Skill Recommender

Analyzes market demand and the configured personal
skill profile to identify learning priorities.

| Priority | Skill | Job Count | Demand |
|---|---|---:|---:|
| 1 | Python | 20 | 13.33% |
| 2 | Automation | 5 | 3.33% |
| 3 | Data Modeling | 4 | 2.67% |

The recommendation engine combines database-driven
skill gap identification with Gemini-generated
learning guidance.

### AI Market Intelligence

Automatically generates structured reports covering:

- Executive summary
- Early-career opportunities
- In-demand skills
- Hiring company analysis
- Salary insights
- AI skill categories
- Career recommendations
- Dataset limitations

### AI Career Assistant

An interactive chatbot that answers natural language
questions using MySQL-derived dataset context and
the Google Gemini API.

Example questions:

- How many fresher jobs are in the dataset?
- What is the average base salary in Bengaluru?
- Which skills should I prioritize?
- Which companies have the most job postings?
- What are my personal skill gaps?

The assistant uses prompt instructions to reduce
unsupported claims and distinguish historical
dataset insights from real-time job opportunities.

---

## Streamlit Web Application

### Market Overview

Displays database-powered KPIs and skill analytics.

![Streamlit Overview](screenshots/streamlit_overview.png)

### AI Career Assistant

Provides natural language interaction with
job market data.

![AI Career Assistant](screenshots/ai_career_assistant.png)

### Personalized Learning Roadmap

Generates learning plans based on skill gaps
and selected roadmap duration.

![Learning Roadmap](screenshots/learning_roadmap.png)

### AI Market Insights

Generates downloadable market intelligence reports.

![AI Market Insights](screenshots/ai_market_insights.png)

---

## Key Findings

- The dataset contains 421 Bengaluru-related
  job postings.

- 150 postings represent early-career opportunities,
  approximately 35.63% of the dataset.

- Only 19 postings explicitly have a minimum
  experience requirement of zero years.

- Data Analysis and SQL are among the most
  frequently observed early-career skill keywords.

- Python is the highest-demand identified
  beginner-level skill gap in the configured profile.

- Salary information is available for only
  20.67% of postings.

- Available base salary records average
  approximately ₹6.60 LPA.

- AI classification separates job titles and
  generic keywords from more actionable
  learning skills.

---

## Generated Reports

- [Personalized Learning Roadmap](reports/HireLens_Learning_Roadmap.md)
- [AI Market Intelligence Report](reports/HireLens_Market_Intelligence.md)

These reports demonstrate how structured market
analytics can be converted into actionable
AI-assisted recommendations.

---

## Project Structure

```text
HireLens-AI/
│
├── .streamlit/
│   └── config.toml
│
├── ai/
│   ├── __init__.py
│   ├── db_connection.py
│   ├── gemini_client.py
│   ├── skill_classifier.py
│   ├── store_classified_skills.py
│   ├── skill_recommender.py
│   ├── market_insights.py
│   └── career_assistant.py
│
├── assets/
│   └── hirelens_logo.png
│
├── dashboard/
│   ├── Bengaluru_Job_Market_Analysis.pbix
│   └── Bengaluru_Job_Market_Analysis.pdf
│
├── data/
├── notebooks/
│
├── reports/
│   ├── HireLens_Learning_Roadmap.md
│   └── HireLens_Market_Intelligence.md
│
├── screenshots/
│
├── sql/
│   ├── database_setup.sql
│   └── analysis_queries.sql
│
├── .env.example
├── .gitignore
├── app.py
├── requirements.txt
└── README.md
```

---

## Installation and Setup

### Prerequisites

- Python 3.10
- MySQL Server
- MySQL Workbench
- Google Gemini API key
- Power BI Desktop (optional, for editable dashboards)

### Step 1: Clone the Repository

```bash
git clone https://github.com/swatisucharita-04/HireLens-AI.git
cd HireLens-AI
```

### Step 2: Create Virtual Environment

```bash
python -m venv venv
```

Activate on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

Activate on Linux or macOS:

```bash
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Set Up MySQL Database

1. Open MySQL Workbench.
2. Navigate to Server > Data Import.
3. Select Import from Self-Contained File.
4. Select `sql/database_setup.sql`.
5. Start the import.
6. Verify the `hirelens_db` database.

Use a fresh database or back up your existing
database before importing.

### Step 5: Configure Environment Variables

Copy `.env.example` to `.env`.

```dotenv
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=gemini-2.5-flash

DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=hirelens_db
```

Never commit private credentials to GitHub.

### Step 6: Test Database Connection

```bash
python -m ai.db_connection
```

### Step 7: Test Gemini Integration

```bash
python -m ai.gemini_client
```

### Step 8: Run the Application

```bash
python -m streamlit run app.py
```

Open:

http://localhost:8501

---

## Command-Line AI Modules

### Skill Classification

```bash
python -m ai.skill_classifier
```

### Store AI Classification Results

```bash
python -m ai.store_classified_skills
```

Classification regeneration is optional if the database
export already contains the classified keywords.

### Personalized Skill Recommendations

```bash
python -m ai.skill_recommender
```

### Market Intelligence Report

```bash
python -m ai.market_insights
```

### Career Intelligence Assistant

```bash
python -m ai.career_assistant
```

---

## Data and AI Limitations

- The dataset represents a historical snapshot
  rather than live job vacancies.

- The dataset contains Bengaluru-related postings,
  including multi-location opportunities.

- Skill demand is calculated from early-career
  job postings rather than all postings.

- Aggregated keyword mentions are not equivalent
  to unique job posting counts.

- Salary data is unavailable for approximately
  79.33% of the dataset.

- Available salary values may include third-party
  estimates.

- AI classification may contain semantic errors.

- AI-generated responses may contain inaccuracies
  despite prompt-based guardrails.

- The personal skill profile is currently configured
  in the application source code.

- Chat history is displayed within the session,
  but conversational memory is not implemented.

- Career recommendations do not guarantee employment.

---

## Future Enhancements

- Automated job market data refresh
- Live job API integration
- Dynamic user skill assessments
- Resume-to-job skill matching
- Multi-user profiles and authentication
- Conversational memory
- AI response evaluation framework
- Automated report generation
- Docker containerization
- Cloud deployment
- CI/CD integration

---

## Skills Demonstrated

### Data Analytics

- Data cleaning and preprocessing
- Exploratory data analysis
- SQL analytics
- Data visualization
- Business intelligence
- KPI development
- Skill gap analysis
- Insight generation

### AI Engineering

- Generative AI API integration
- Prompt engineering
- Structured keyword classification
- Database-grounded AI context
- Personalized recommendation generation
- AI guardrails
- API error handling

### Application Development

- Python modular programming
- Database connectivity
- Streamlit development
- Environment variable management
- Interactive application design
- Downloadable report generation
- Version control

---

## Author

**Swatisucharita Apatta**

GitHub: https://github.com/swatisucharita-04

---

<div align="center">

**HireLens AI**

*Explore the market. Identify your gaps. Build your future.*

</div>