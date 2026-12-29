import streamlit as st
import pandas as pd

from ai.career_assistant import (
    build_context,
    answer_question
)

from ai.skill_recommender import (
    recommend_skills,
    MY_SKILLS
)

from ai.market_insights import generate_market_insights


# Page configuration
st.set_page_config(
    page_title="HireLens AI",
    page_icon="assets/hirelens_logo.png",
    layout="wide"
)

# Custom styling
st.markdown("""
<style>

    .stApp {
        background-color: #F4F6FA;
    }

    [data-testid="stSidebar"] {
        background-color: #13163F;
    }

    [data-testid="stSidebar"] * {
        color: #FFFFFF;
    }

    [data-testid="stMetric"] {
        background-color: #FFFFFF;
        padding: 20px;
        border-radius: 12px;
        border: 1px solid #E2E8F0;
    }

    [data-testid="stMetricLabel"] {
        color: #475569;
    }

    [data-testid="stMetricValue"] {
        color: #13163F;
    }

    .stButton > button {
        background-color: #4338CA;
        color: white;
        border: none;
        border-radius: 8px;
        padding: 10px 20px;
    }

</style>
""", unsafe_allow_html=True)


# Session state
if "market_context" not in st.session_state:

    try:

        with st.spinner("Loading MySQL job market data..."):

            st.session_state.market_context = build_context()

    except Exception:

        st.error(
            "Unable to load market data. "
            "Please check your MySQL connection."
        )

        st.stop()


if "messages" not in st.session_state:
    st.session_state.messages = []

if "roadmap" not in st.session_state:
    st.session_state.roadmap = None

if "market_report" not in st.session_state:
    st.session_state.market_report = None


# Load data
context = st.session_state.market_context

summary = context["market_summary"]

overview = summary["market_overview"]

market_skills = context["all_market_skills"]

priority_skills = context["priority_skill_gaps"]


# Sidebar navigation
with st.sidebar:

    st.image(
        "assets/hirelens_logo.png",
        width=85
    )

    st.title("HireLens AI")

    st.caption("Career & Job Market Intelligence")

    st.divider()

    page = st.radio(
        "Navigation",
        [
            "Market Overview",
            "AI Career Assistant",
            "Learning Roadmap",
            "AI Market Insights"
        ]
    )

    st.divider()

    st.success("MySQL data loaded")

    st.write("Location: Bengaluru")

    st.write("Powered by Google Gemini")

    st.caption("Historical job market dataset")


# PAGE 1: MARKET OVERVIEW
if page == "Market Overview":

    st.title("Bengaluru Job Market Overview")

    st.caption(
        "Hiring opportunities, compensation "
        "and skill demand analysis"
    )

    col1, col2, col3, col4 = st.columns(4)

    with col1:

        st.metric(
            "Total Jobs",
            overview["total_jobs"]
        )

    with col2:

        st.metric(
            "Early-Career Jobs",
            overview["early_career_jobs"]
        )

    with col3:

        st.metric(
            "Fresher Jobs",
            overview["fresher_jobs"]
        )

    with col4:

        st.metric(
            "Average Base Salary",
            f"₹{float(overview['avg_salary_lpa']):.2f} LPA"
        )

    st.divider()

    col5, col6 = st.columns(2)

    with col5:

        st.metric(
            "Jobs with Salary Data",
            overview["jobs_with_salary"]
        )

    with col6:

        st.metric(
            "Salary Availability",
            f"{float(overview['salary_availability_percentage']):.2f}%"
        )

    st.divider()

    # Top market skills
    st.subheader("Top 10 In-Demand Skills")

    skills_df = pd.DataFrame(market_skills)

    skills_df = skills_df[
        ~skills_df["category"].isin([
            "Job Title",
            "Generic / Other",
            "Unclassified"
        ])
    ]

    top_skills = skills_df.sort_values(
        by="job_count",
        ascending=False
    ).head(10)

    st.bar_chart(
        top_skills.set_index("skill")["job_count"],
        horizontal=True,
        color="#4338CA"
    )

    st.caption(
        "Skill demand is based on early-career job postings."
    )

    st.divider()

    # AI categories
    st.subheader("AI Skill Category Distribution")

    categories_df = pd.DataFrame(
        summary["skill_categories"]
    )

    st.bar_chart(
        categories_df.set_index("category")["total_keywords"],
        horizontal=True,
        color="#0D9488"
    )

    st.caption(
        "AI classification coverage does not represent accuracy."
    )

    st.divider()

    st.info(
        "This dashboard uses a historical Bengaluru dataset. "
        "Salary averages are calculated from available salary "
        "records, including estimates, and do not represent "
        "the entire job market."
    )


# PAGE 2: AI CAREER ASSISTANT
elif page == "AI Career Assistant":

    st.title("AI Career Intelligence Assistant")

    st.caption(
        "Ask questions based on the Bengaluru job market dataset."
    )

    st.info(
        "Powered by Gemini and MySQL. "
        "Questions and relevant dataset context are sent to Gemini."
    )

    st.markdown("""
    **You can ask about:**

    - Fresher and early-career opportunities
    - Salary analysis
    - In-demand skills
    - Hiring companies
    - Personal skill gaps
    - Career recommendations
    """)

    if st.button("Clear Chat"):

        st.session_state.messages = []
        st.rerun()

    # Display previous chat messages
    for message in st.session_state.messages:

        with st.chat_message(message["role"]):

            st.markdown(message["content"])

    # User input
    question = st.chat_input(
        "Ask HireLens AI a question..."
    )

    if question:

        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):

            st.markdown(question)

        with st.chat_message("assistant"):

            with st.spinner("HireLens AI is analyzing..."):

                try:

                    response = answer_question(
                        question,
                        context
                    )

                    st.markdown(response)

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": response
                    })

                except Exception:

                    st.error(
                        "Unable to generate a response. "
                        "Please check your Gemini API "
                        "configuration or try again later."
                    )


# PAGE 3: PERSONALIZED LEARNING ROADMAP
elif page == "Learning Roadmap":

    st.title("Personalized Learning Roadmap")

    st.caption(
        "Identify skill gaps and generate "
        "market-driven learning recommendations."
    )

    st.subheader("Current Skill Profile")

    profile_df = pd.DataFrame(
        list(MY_SKILLS.items()),
        columns=["Skill", "Proficiency"]
    )

    profile_df["Skill"] = (
        profile_df["Skill"].str.title()
    )

    st.dataframe(
        profile_df,
        hide_index=True,
        use_container_width=True
    )

    st.divider()

    st.subheader("High-Priority Skill Gaps")

    if priority_skills:

        priority_df = pd.DataFrame(priority_skills)

        priority_df = priority_df[[
            "normalized_skill",
            "category",
            "job_count",
            "demand_percentage"
        ]]

        priority_df.columns = [
            "Skill",
            "Category",
            "Job Postings",
            "Demand (%)"
        ]

        st.dataframe(
            priority_df,
            hide_index=True,
            use_container_width=True
        )

    else:

        st.info("No assessed beginner-level skill gaps found.")

    st.divider()

    st.subheader("Generate Your Learning Plan")

    days = st.selectbox(
        "Select roadmap duration",
        [15, 30, 60, 90],
        index=1
    )

    if st.button("Generate AI Learning Roadmap"):

        with st.spinner("Generating personalized roadmap..."):

            try:

                st.session_state.roadmap = recommend_skills(
                    MY_SKILLS,
                    days=days
                )

            except Exception:

                st.error(
                    "Unable to generate the roadmap. "
                    "Please try again later."
                )

    if st.session_state.roadmap:

        st.markdown(st.session_state.roadmap)

        st.download_button(
            label="Download Learning Roadmap",
            data=st.session_state.roadmap,
            file_name="HireLens_Learning_Roadmap.md",
            mime="text/markdown"
        )


# PAGE 4: AI MARKET INSIGHTS
elif page == "AI Market Insights":

    st.title("AI Market Intelligence")

    st.caption(
        "Generate an AI-powered report "
        "using actual MySQL market statistics."
    )

    st.markdown("""
    The report includes:

    - Executive summary
    - Fresher and early-career opportunities
    - Leading skills
    - Hiring company analysis
    - Salary insights
    - AI skill category analysis
    - Career recommendations
    - Dataset limitations
    """)

    if st.button("Generate Market Intelligence Report"):

        with st.spinner("Analyzing job market data..."):

            try:

                st.session_state.market_report = (
                    generate_market_insights()
                )

            except Exception:

                st.error(
                    "Unable to generate the market report. "
                    "Please try again later."
                )

    if st.session_state.market_report:

        st.markdown(st.session_state.market_report)

        st.download_button(
            label="Download Market Report",
            data=st.session_state.market_report,
            file_name="HireLens_Market_Intelligence.md",
            mime="text/markdown"
        )


# Footer
st.divider()

st.caption(
    "HireLens AI | Python • MySQL • Power BI • "
    "Google Gemini • Streamlit"
)