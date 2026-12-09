import streamlit as st
from groq import Groq

# -------------------------------
# PAGE CONFIGURATION
# -------------------------------
st.set_page_config(
    page_title="Roadmap Generator",
    page_icon="🎯",
    layout="wide"
)

# -------------------------------
# CUSTOM DESIGN
# -------------------------------
st.markdown("""
<style>
.main {
    background-color: #f5f7fb;
}
.stButton button {
    background-color: #6c63ff;
    color: white;
    border-radius: 10px;
    width: 100%;
    height: 45px;
    font-weight: bold;
}
.stButton button:hover {
    background-color: #554be8;
    color: white;
}
h1 {
    color: #25245c;
}
</style>
""", unsafe_allow_html=True)

# -------------------------------
# GROQ API CONNECTION
# -------------------------------
try:
    client = Groq(api_key=st.secrets["GROQ_API_KEY"])
except Exception:
    st.error(
        "Groq API Key not found. "
        "Please configure it in Streamlit Secrets."
    )
    st.stop()

# -------------------------------
# ROADMAP GENERATION FUNCTION
# -------------------------------
def generate_roadmap(skill, level, duration, hours):
    if not skill or not skill.strip():
        return "Please enter a skill name."

    if hours <= 0:
        return "Please enter valid study hours."

    prompt = f"""
You are an expert AI Learning Mentor.

Create a personalized learning roadmap using these details:

Skill: {skill}
Current Level: {level}
Learning Duration: {duration}
Daily Study Hours: {hours}

Generate a complete and realistic roadmap.

Include the following sections:
1. Learning Overview
2. Learning Strategy
3. Weekly or Monthly Learning Plan
4. Topics and Subtopics
5. Tools and Technologies
6. Practical Exercises
7. Beginner to Advanced Projects
8. Free Learning Resources with URLs
9. Progress Milestones
10. Daily Study Timetable
11. Final Learning Outcomes

Important Instructions:
- Adjust the roadmap according to the user's current level.
- Avoid repeating topics the user already knows.
- Divide the learning journey into clear phases.
- Keep the plan achievable within the selected duration.
- Make explanations simple and beginner-friendly.
- Include practical examples and real-world projects.
- Use proper headings, tables and bullet points.
"""

    try:
        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[
                {
                    "role": "system",
                    "content": "You are an expert AI Learning Roadmap Generator."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.6,
            max_completion_tokens=6000
        )
        return response.choices[0].message.content

    except Exception as e:
        return f"Error generating roadmap: {str(e)}"

# -------------------------------
# APPLICATION HEADER
# -------------------------------
st.title("🎯 Roadmap Generator")
st.subheader("Your Personal AI Learning Assistant")

st.write(
    "Create a personalized learning roadmap based on your "
    "skill level, learning goals, available time and daily study hours."
)

st.divider()

# -------------------------------
# USER INPUT FORM
# -------------------------------
st.header("📝 Enter Your Learning Details")

with st.form("roadmap_form"):
    skill = st.text_input(
        "Skill Name",
        placeholder="e.g. Python, Data Science, AI"
    )

    level = st.selectbox(
        "Current Skill Level",
        ["Beginner", "Intermediate", "Good Knowledge"]
    )

    duration = st.selectbox(
        "Learning Duration",
        [
            "2 Weeks",
            "1 Month",
            "2 Months",
            "3 Months",
            "6 Months",
            "9 Months",
            "12 Months"
        ],
        index=3
    )

    hours = st.slider(
        "Daily Study Hours",
        min_value=1,
        max_value=12,
        value=2
    )

    generate_button = st.form_submit_button(
        "🚀 Generate My Roadmap"
    )

# -------------------------------
# DISPLAY GENERATED ROADMAP
# -------------------------------
if generate_button:
    if not skill.strip():
        st.warning("Please enter a skill name.")
    else:
        with st.spinner("AI is creating your personalized roadmap..."):
            roadmap = generate_roadmap(
                skill,
                level,
                duration,
                hours
            )

        st.divider()
        st.header("📚 Your Personalized Roadmap")
        st.markdown(roadmap)

        st.download_button(
            label="📥 Download Roadmap",
            data=roadmap,
            file_name="My_Learning_Roadmap.md",
            mime="text/markdown"
        )

# -------------------------------
# FOOTER
# -------------------------------
st.divider()
st.markdown("**Roadmap Generator**  \nPowered by Groq AI")
