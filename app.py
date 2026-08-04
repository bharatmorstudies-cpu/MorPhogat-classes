import streamlit as st

# 1. Page Configuration
st.set_page_config(page_title="MorPhogat Classes", page_icon="📚", layout="centered")

# 2. Initialize Session State Variables
if "user_role" not in st.session_state:
    st.session_state.user_role = None

# --- ONBOARDING SCREEN ---
if st.session_state.user_role is None:
    st.progress(0.25)
    st.title("Who are you?")
    st.write("Choose so we can build the best plan for you")
    st.write("---")

    with st.container(border=True):
        col1, col2 = st.columns([1, 4])
        with col1: st.markdown("<h3>👪</h3>", unsafe_allow_html=True)
        with col2:
            st.markdown("**Parent with Student**")
            st.caption("We are sitting together")
            if st.button("Select Parent + Student", key="btn_both"):
                st.session_state.user_role = "Parent"
                st.rerun()

    st.write("")

    with st.container(border=True):
        col1, col2 = st.columns([1, 4])
        with col1: st.markdown("<h3>🎒</h3>", unsafe_allow_html=True)
        with col2:
            st.markdown("**Only Student**")
            st.caption("I'm doing this myself")
            if st.button("Select Student", key="btn_student"):
                st.session_state.user_role = "Student"
                st.rerun()

    st.write("")

    with st.container(border=True):
        col1, col2 = st.columns([1, 4])
        with col1: st.markdown("<h3>🧑‍🍼</h3>", unsafe_allow_html=True)
        with col2:
            st.markdown("**Only Parent**")
            st.caption("For my child")
            if st.button("Select Parent Only", key="btn_parent"):
                st.session_state.user_role = "Parent"
                st.rerun()

# --- MAIN LEARNING PORTAL ---
else:
    # Sidebar Setup
    if st.sidebar.button("🔄 Reset Role Selection"):
        st.session_state.user_role = None
        st.rerun()

    st.sidebar.write(f"Logged in as: **{st.session_state.user_role}**")
    
    # Dynamically change sidebar menu items based on role
    if st.session_state.user_role == "Parent":
        menu_options = ["Home Dashboard", "Attendance Tracker", "Grades & Progress Reports"]
    else:
        menu_options = ["Home Dashboard", "Physics Lectures", "Chemistry Lectures", "Mathematics Lectures"]
        
    subject = st.sidebar.radio("Navigation Menu:", menu_options)

    st.title(f"📚 MorPhogat Classes")
    st.caption(f"Viewing interface tailored for: {st.session_state.user_role}")
    st.write("---")

    # PARENT-SPECIFIC VIEWS
    if subject == "Attendance Tracker":
        st.subheader("🗓️ Student Attendance Record")
        st.info("Showing live log for student: **Bharat Mor**")
        
        # Displaying an interactive data check
        st.date_input("Filter logs by date range:")
        st.success("✅ August 2026 Attendance: **94.2%** (Target Met)")
        
        # Mock logs
        st.text("• Mon, Aug 3: Present (Checked in at 09:02 AM)")
        st.text("• Fri, Jul 31: Present (Checked in at 08:55 AM)")
        st.text("• Thu, Jul 30: Absent (Leave approved)")

    elif subject == "Grades & Progress Reports":
        st.subheader("📈 Academic Performance Card")
        
        col1, col2, col3 = st.columns(3)
        col1.metric("Math Mock Test", "88/100", "+4%")
        col2.metric("Physics Quiz", "42/50", "-2%")
        col3.metric("Chemistry Board Prep", "91/100", "+7%")
        
        st.markdown("### Teacher Comments")
        st.warning("💬 *Focus is strong in math problems. Needs to review Organic Chemistry definitions before next Friday's chapter evaluation.*")

    # STUDENT-SPECIFIC LECTURE VIEWS
    elif "Lectures" in subject:
        st.subheader(f"🎬 {subject}")
        st.markdown("### Chapter 1 Foundation Video")
        st.video("https://youtube.com")
        st.download_button("📥 Download PDF Workbook", "Mock data", "workbook.pdf")

    # SHARED HOME PAGE DASHBOARD
    else:
        st.subheader("📢 Portal Announcements")
        st.info("🚨 Scheduled Server Maintenance: Saturday night at 11 PM IST.")
        st.success("🎯 New mock exams uploaded to the server system directory storage.")
