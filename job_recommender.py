import pandas as pd
import os
import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


SKILLS_DB = [
    "python", "java", "sql", "machine learning", "deep learning",
    "tensorflow", "pytorch", "aws", "docker", "kubernetes",
    "react", "node", "django", "flask", "html", "css",
    "javascript", "c++", "data analysis", "nlp", "linux"
]

@st.cache_resource
def load_model():

    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(BASE_DIR, "job_descriptions.csv")

    df = pd.read_csv(file_path)
    df = df[['Job Title', 'Job Description']]

    def preprocess(text):
        text = str(text).lower()
        text = text.replace('\n', ' ')
        return text

    df['combined'] = (df['Job Title'] * 3) + " " + df['Job Description']
    df['combined'] = df['combined'].apply(preprocess)

    vectorizer = TfidfVectorizer(
        max_features=3000,
        ngram_range=(1,2),
        stop_words='english'
    )

    job_vectors = vectorizer.fit_transform(df['combined'])

    return df, vectorizer, job_vectors, preprocess


def get_skills_for_role(user_input, top_n=5):
    df, vectorizer, job_vectors, preprocess = load_model()

    user_clean = preprocess(user_input)
    user_vec = vectorizer.transform([user_clean])

    scores = cosine_similarity(user_vec, job_vectors)
    df['score'] = scores[0]

    top_jobs = df.sort_values(by='score', ascending=False).head(top_n)

    text = " ".join(top_jobs['Job Description']).lower()

    found_skills = []

    for skill in SKILLS_DB:
        if skill in text:
            found_skills.append(skill)

    return found_skills[:10]