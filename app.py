
import streamlit as st

from agent import ask as ask_student
from studyplan import ask as ask_studyplan

st.set_page_config(
    page_title="Student Helper AI",
    page_icon="🎓",
    layout="centered"
)

st.title("🎓 Student Helper AI")
st.caption("Your AI-powered academic assistant")

st.divider()

assistant = st.radio(
    "Choose your assistant",
    ["Student Assistant", "Study Plan Generator"],
    horizontal=True
)

if assistant == "Student Assistant":

    st.subheader("Student Assistant")

    st.write(
        "Ask about course schedules, AI definitions, "
        "study hours, or generate quiz questions."
    )

    placeholder = (
        "Example: Give me a quiz question about Python."
    )

else:

    st.subheader("Study Plan Generator")

    st.write(
        "Generate a personalized study plan "
        "with topics, hours, and a practical tip."
    )

    placeholder = (
        "Example: Create a LangChain study plan. "
        "Allocate 1 hour per topic."
    )


user_prompt = st.text_area(
    "Enter your prompt",
    placeholder=placeholder,
    height=120
)


if st.button("Ask AI", type="primary"):

    if not user_prompt.strip():

        st.warning("Please enter a prompt.")

    else:

        with st.spinner("AI is thinking..."):

            try:

                if assistant == "Student Assistant":

                    response = ask_student(user_prompt)

                    st.subheader("Assistant Response")
                    st.write(response)

                else:

                    plan = ask_studyplan(user_prompt)

                    st.subheader("Your Study Plan")

                    st.write("**Topics:**")

                    for i, topic in enumerate(plan.topics, 1):
                        st.write(f"{i}. {topic}")

                    st.write(
                        f"**Hours per topic:** "
                        f"{plan.hours_per_topic}"
                    )

                    st.write(
                        f"**Total study hours:** "
                        f"{plan.total_hours}"
                    )

                    st.info(f"Study Tip: {plan.tip}")

            except Exception as e:

                st.error(f"Something went wrong: {e}")
