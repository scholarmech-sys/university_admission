import streamlit as st

from llm_config import get_llm
from crew import run_admission_system


st.set_page_config(
    page_title="AI Admission Advisor",
    page_icon="🎓"
)

st.title("🎓 AI Admission Advisor")

st.write(
    "Check your university admission eligibility "
    "and receive program recommendations."
)

st.header("Student Information")

name = st.text_input("Student Name")

qualification = st.text_input(
    "Previous Qualification"
)

cgpa = st.number_input(
    "CGPA",
    min_value=0.0,
    max_value=4.0,
    value=3.0
)

english_score = st.text_input(
    "IELTS / TOEFL Score"
)

country = st.text_input(
    "Preferred Study Country"
)

degree = st.selectbox(
    "Desired Degree",
    ["BS", "MS", "MPhil", "PhD"]
)

requirements = st.text_area(
    "Paste University Admission Requirements",
    height=200
)


if st.button("Analyze My Eligibility"):

    if not name or not qualification or not requirements.strip():
        st.warning(
            "Please enter your name, qualification "
            "and admission requirements."
        )

    else:

        student = f"""
        Name: {name}
        Qualification: {qualification}
        CGPA: {cgpa}
        English Score: {english_score}
        Preferred Country: {country}
        Desired Degree: {degree}
        """

        try:

            with st.spinner("AI agents are working..."):

                llm = get_llm()

                result = run_admission_system(
                    llm,
                    student,
                    requirements
                )

            st.success("Analysis completed!")

            st.subheader("Admission Assessment")

            st.markdown(result.raw)

        except Exception as e:

            st.error(f"Error: {e}")
