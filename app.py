import streamlit as st
import json

# --- PAGE SETTINGS ---
st.set_page_config(page_title="Mindful Eating Survey", layout="centered")

# --- TITLE ---
st.title("📝 Mindful Eating During Study Breaks Survey")
st.write("Please fill your details and answer all questions.")

# --- QUESTIONS ---
questions = [
    "How mindful are you when eating during study breaks?",
    "How well does your food maintain your energy levels?",
    "How often do you choose healthy snacks during study?",
    "How aware are you of your hunger while studying?",
    "How often do you eat too quickly during breaks?",
    "How well do you stay hydrated while studying?",
    "How often do you rely on sugary snacks for energy?",
    "How focused do you feel after eating?",
    "How often do you skip meals during study sessions?",
    "How satisfied do you feel after eating during breaks?",
    "How often do you plan your meals ahead while studying?",
    "How often do you eat mindlessly while doing other tasks?",
    "How well do you manage snack portions during study?",
    "How often do you eat snacks for emotional reasons while studying?",
    "How often do you feel sluggish after eating during study breaks?"
]

options = ["0", "1", "2", "3", "4"]

# --- SCORE FUNCTION ---
def interpret_score(score):
    if score <= 15:
        return "Excellent mindful eating"
    elif score <= 30:
        return "Good energy maintenance"
    elif score <= 45:
        return "Moderate practice"
    elif score <= 60:
        return "Low maintenance"
    else:
        return "Very low mindful eating"

# --- USER INPUT ---
name = st.text_input("Given Name")
surname = st.text_input("Surname")
sid = st.text_input("Student ID")

# --- SURVEY ---
if st.button("Start Survey"):

    if not name or not surname or not sid:
        st.error("Please fill all fields")
    else:
        total_score = 0
        answers = []

        st.write("### Answer all questions:")

        for i, q in enumerate(questions):
            ans = st.radio(f"{i+1}. {q}", options, key=i)
            score = int(ans)
            total_score += score
            answers.append(score)

        if st.button("Submit"):
            result = interpret_score(total_score)

            st.success(f"Result: {result}")
            st.write(f"Total Score: {total_score}")

            # Save data
            data = {
                "name": name,
                "surname": surname,
                "student_id": sid,
                "score": total_score,
                "result": result,
                "answers": answers
            }

            json_data = json.dumps(data, indent=2)

            st.download_button(
                "Download Results",
                json_data,
                file_name=f"{sid}_result.json"
            )