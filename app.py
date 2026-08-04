import streamlit as st

# 1. Page Configuration
st.set_page_config(page_title="MorPhogat Classes", page_icon="📚", layout="centered")

# 2. Check if the user has already chosen their role
if "user_role" not in st.session_state:
    st.session_state.user_role = None

# --- ONBOARDING SCREEN (If no role is selected yet) ---
if st.session_state.user_role is None:
    # Top progress indicator lookalike
    st.progress(0.25)
    
    st.title("Who are you?")
    st.write("Choose so we can build the best plan for you")
    st.write("---") # Visual separator line

    # Option 1: Parent with Student
    with st.container(border=True):
        col1, col2 = st.columns([1, 4])
        with col1:
            st.markdown("<h3>👪</h3>", unsafe_allow_html=True) # Emoji placeholder for icon
        with col2:
            st.markdown("**Parent with Student**")
            st.caption("We are sitting together")
            if st.button("Select Parent + Student", key="btn_both"):
                st.session_state.user_role = "Parent + Student"
                st.rerun()

    st.write("") # Spacing

    # Option 2: Only Student
    with st.container(border=True):
        col1, col2 = st.columns([1, 4])
        with col1:
            st.markdown("<h3>🎒</h3>", unsafe_allow_html=True)
        with col2:
            st.markdown("**Only Student**")
            st.caption("I'm doing this myself")
            if st.button("Select Student", key="btn_student"):
                st.session_state.user_role = "Student"
                st.rerun()

    st.write("") # Spacing

    # Option 3: Only Parent
    with st.container(border=True):
        col1, col2 = st.columns([1, 4])
        with col1:
            st.markdown("<h3>🧑‍🍼</h3>", unsafe_allow_html=True)
        with col2:
            st.markdown("**Only Parent**")
            st.caption("For my child")
            if st.button("Select Parent", key="btn_parent"):
                st.session_state.user_role = "Parent"
                st.rerun()

# --- MAIN LEARNING PORTAL (Shows up AFTER clicking a selection) ---
else:
    # Add a reset button in the sidebar so you can test the onboarding flow again
    if st.sidebar.button("🔄 Reset Role Selection"):
        st.session_state.user_role = None
        st.rerun()

    st.sidebar.write(f"Logged in as: **{st.session_state.user_role}**")
    st.sidebar.header("Navigation")
    subject = st.sidebar.radio(
        "Choose a Subject:",
        ["Home", "Physics", "Chemistry", "Mathematics"]
    )

    st.title(f"📚 MorPhogat Classes ({st.session_state.user_role} Portal)")
    
    if subject == "Home":
        st.subheader("Announcements & Live Updates")
        st.info("📢 New Mock Test for Mathematics is live this Sunday at 10:00 AM!")
        
        col1, col2 = st.columns(2)
        col1.metric("Available Courses", "3 Modules")
        col2.metric("Total Video Lectures", "12 Hours")

    elif subject == "Physics":
        st.subheader("⚛️ Physics - Class 12")
        st.markdown("### Lesson 1: Electrostatics")
        st.video("https://youtube.com") 

    elif subject == "Chemistry":
        st.subheader("🧪 Chemistry - Class 12")
        st.markdown("### Lesson 1: Organic Chemistry Basics")
        st.video("https://youtube.com")

    elif subject == "Mathematics":
        st.subheader("📐 Mathematics - Class 12")
        st.markdown("### Lesson 1: Calculus & Integration")
        st.video("https://youtube.com")
