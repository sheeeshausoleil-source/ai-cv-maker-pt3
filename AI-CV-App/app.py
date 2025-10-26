
import streamlit as st
import openai

# Set your OpenAI API key
openai.api_key = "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"

st.title("AI CV Generator")

# User inputs
name = st.text_input("Full Name")
position = st.text_input("Position Applying For")
experience = st.text_area("Work Experience")
education = st.text_area("Education")
skills = st.text_area("Skills (optional)")

if st.button("Generate CV"):
    if not name or not position:
        st.warning("Please enter at least your name and the position.")
    else:
        with st.spinner("Generating CV..."):
            prompt = f"""
            Write a professional CV for the following person:

            Name: {name}
            Position: {position}
            Experience: {experience}
            Education: {education}
            Skills: {skills}

            Format it as a clean, professional CV suitable for job applications.
            """

            try:
                # Use the ChatCompletion API
                response = openai.chat.completions.create(
                    model="gpt-3.5-turbo",
                    messages=[
                        {"role": "system", "content": "You are a professional CV writer."},
                        {"role": "user", "content": prompt}
                    ],
                    temperature=0.7
                )

                cv_text = response.choices[0].message.content
                st.subheader("Generated CV")
                st.text(cv_text)

            except Exception as e:
                st.error(f"Error generating CV: {e}")
