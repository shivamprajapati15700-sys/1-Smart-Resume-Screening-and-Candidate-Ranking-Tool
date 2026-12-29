import streamlit as st

st.title("Resume Screening")
st.write("Resume ke skills ko job ki required skills se compare karein.")

resume_skills = st.text_area("Resume ke skills (comma se alag karein)")
job_skills = st.text_area("Job ke required skills (comma se alag karein)")

if st.button("Screen Resume"):
    resume = {s.strip().lower() for s in resume_skills.split(",") if s.strip()}
    required = {s.strip().lower() for s in job_skills.split(",") if s.strip()}

    if not resume or not required:
        st.warning("Dono boxes mein skills likhein.")
    else:
        matched = resume & required
        score = round(len(matched) / len(required) * 100)

        st.subheader(f"Match score: {score}%")
        st.write("Matched skills:", ", ".join(sorted(matched)) or "Koi match nahi")
        st.write("Missing skills:", ", ".join(sorted(required - resume)) or "Koi nahi")
