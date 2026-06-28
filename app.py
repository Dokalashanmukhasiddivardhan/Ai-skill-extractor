import streamlit as st
from job_recommender import get_skills_for_role

st.set_page_config(page_title="AI Skill Extractor", layout="centered")

st.title(" Job Role → Required Skills")
st.write("Enter a job role and get required skills ")

job_input = st.text_input("Enter job role (e.g., Backend Developer, ML Engineer):")

if st.button("Get Required Skills"):
    if job_input.strip() == "":
        st.warning("Please enter a job role!")
    else:
        skills = get_skills_for_role(job_input)

        st.subheader(" Required Skills")

        if len(skills) == 0:
            st.write("No skills found ")
        else:
            for skill in skills:
                st.write(f" {skill}")