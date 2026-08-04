import streamlit as st

# 1. Page Configuration (Sets the title and mobile-responsive layout)
st.set_page_config(page_title="MorPhogat Classes", page_icon="📚", layout="centered")

# 2. App Title & Branding
st.title("📚 MorPhogat Classes")
st.write("Welcome to your learning portal! Select a subject from the sidebar to begin.")

# 3. Sidebar Navigation for Subjects
st.sidebar.header("Navigation")
subject = st.sidebar.radio(
    "Choose a Subject:",
    ["Home", "Physics", "Chemistry", "Mathematics"]
)

# 4. App Content Based on Selection
if subject == "Home":
    st.subheader("Announcements & Live Updates")
    st.info("📢 New Mock Test for Mathematics is live this Sunday at 10:00 AM!")
    st.success("💡 Tip: Download the PDF notes before watching the video lectures.")
    
    # Quick statistics dashboard
    col1, col2 = st.columns(2)
    col1.metric("Available Courses", "3 Modules")
    col2.metric("Total Video Lectures", "12 Hours")

elif subject == "Physics":
    st.subheader("⚛️ Physics - Class 12")
    st.markdown("### Lesson 1: Electrostatics")
    
    # Sample educational video placeholder
    st.video("https://youtube.com") 
    
    # Study Materials Download Section
    st.markdown("#### 📁 Study Resources")
    st.download_button(
        label="📥 Download Electrostatics Lecture Notes (PDF)",
        data="Sample PDF Content: Formula sheet for Coulomb's Law and Electric Fields.",
        file_name="physics_lesson_1_notes.pdf",
        mime="application/pdf"
    )

elif subject == "Chemistry":
    st.subheader("🧪 Chemistry - Class 12")
    st.markdown("### Lesson 1: Organic Chemistry Basics")
    st.video("https://youtube.com")
    
    st.markdown("#### 📁 Study Resources")
    st.download_button(
        label="📥 Download Organic Chemistry Notes (PDF)",
        data="Sample PDF Content: Functional groups reference guide.",
        file_name="chemistry_lesson_1_notes.pdf",
        mime="application/pdf"
    )

elif subject == "Mathematics":
    st.subheader("📐 Mathematics - Class 12")
    st.markdown("### Lesson 1: Calculus & Integration")
    st.video("https://youtube.com")
    
    st.markdown("#### 📁 Study Resources")
    st.download_button(
        label="📥 Download Integration Formula Sheet (PDF)",
        data="Sample PDF Content: Standard integrals table.",
        file_name="math_integration_notes.pdf",
        mime="application/pdf"
    )
