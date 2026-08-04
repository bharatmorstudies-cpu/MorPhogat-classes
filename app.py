import streamlit as st

# 1. High-End Page Configuration
st.set_page_config(
    page_title="MorPhogat Classes", 
    page_icon="🎓", 
    layout="centered",
    initial_sidebar_state="collapsed"
)

# 2. Inject Professional CSS Styling (Clean cards, modern borders, hidden clutter)
st.markdown("""
    <style>
    /* Hide default Streamlit decoration line */
    div[data-testid="stDecoration"] { display: none; }
    
    /* Elegant rounded borders for action cards */
    div[data-testid="stVerticalBlockBorderWrapper"] {
        border-radius: 16px !important;
        padding: 10px !important;
        background-color: rgba(255, 255, 255, 0.03);
    }
    
    /* Subtext style adjustment */
    .caption-text {
        color: #8a8d93;
        font-size: 0.9rem;
    }
    </style>
""", unsafe_allow_html=True)

# 3. Maintain session memory states
if "user_role" not in st.session_state:
    st.session_state.user_role = None
if "authenticated" not in st.session_state:
    st.session_state.authenticated = False

# ==========================================
# PHASE 1: PROFESSIONAL ONBOARDING SCREEN
# ==========================================
if st.session_state.user_role is None:
    # Top Status Progress Indicator bar
    st.progress(0.35)
    st.write("")
    
    # Header Section
    st.title("Who are you?")
    st.markdown("<p class='caption-text'>Choose your profile path below so we can construct your tailored academic portal dashboard.</p>", unsafe_allow_html=True)
    st.write("---")

    # Layout Option A: Parent with Student
    with st.container(border=True):
        col1, col2 = st.columns([1, 4])
        with col1:
            st.markdown("<h2 style='text-align: center; margin: 0;'>👪</h2>", unsafe_allow_html=True)
        with col2:
            st.markdown("### Parent with Student")
            st.markdown("<p class='caption-text'>We are sitting together reviewing progress metrics.</p>", unsafe_allow_html=True)
            if st.button("Continue as Parent + Student Panel", key="p_s_btn", use_container_width=True):
                st.session_state.user_role = "Parent"
                st.rerun()

    st.write("")

    # Layout Option B: Only Student
    with st.container(border=True):
        col1, col2 = st.columns([1, 4])
        with col1:
            st.markdown("<h2 style='text-align: center; margin: 0;'>🎒</h2>", unsafe_allow_html=True)
        with col2:
            st.markdown("### Only Student")
            st.markdown("<p class='caption-text'>I am accessing assignments and regular lectures on my own.</p>", unsafe_allow_html=True)
            if st.button("Continue to Student Learning Desk", key='stud_btn', use_container_width=True):
                st.session_state.user_role = "Student"
                st.rerun()

    st.write("")

    # Layout Option C: Only Parent
    with st.container(border=True):
        col1, col2 = st.columns([1, 4])
        with col1:
            st.markdown("<h2 style='text-align: center; margin: 0;'>👤</h2>", unsafe_allow_html=True)
        with col2:
            st.markdown("### Only Parent")
            st.markdown("<p class='caption-text'>Monitoring performance analytics for my child.</p>", unsafe_allow_html=True)
            if st.button("Continue to Parent Oversight Console", key='parent_btn', use_container_width=True):
                st.session_state.user_role = "Parent"
                st.rerun()

# ==========================================
# PHASE 2: AUTHENTICATED ACCESS AND PORTAL
# ==========================================
else:
    # Standard Professional Sidebar Management
    st.sidebar.markdown(f"🔒 Profile Node: **{st.session_state.user_role}**")
    if st.sidebar.button("🚪 Logout / Reset Portal Flow", use_container_width=True):
        st.session_state.user_role = None
        st.session_state.authenticated = False
        st.rerun()

    # SECURE PASSCODE FOR PARENT PORTAL
    if st.session_state.user_role == "Parent" and not st.session_state.authenticated:
        st.subheader("🔐 Encrypted Parent Access Required")
        st.write("Please provide the administrative security pin code issued by MorPhogat Classes.")
        
        parent_pin = st.text_input("Enter Access Pin:", type="password")
        if st.button("Verify Credentials", use_container_width=True):
            if parent_pin == "1234": # Demo passcode
                st.session_state.authenticated = True
                st.success("Access Authorized.")
                st.rerun()
            else:
                st.error("Invalid Administrative Pin Security Code. Try again.")

    # DISPATCH CORRECT DASHBOARD INTERFACES
    else:
        st.title("🎓 MorPhogat Classes")
        
        # Configure Dynamic Menus
        if st.session_state.user_role == "Parent":
            menu = st.sidebar.radio("Console Navigation", ["Overview", "Attendance Log", "Performance Metrics"])
            
            if menu == "Overview":
                st.subheader("Welcome to the Parent Oversight Dashboard")
                st.info("🎯 Student Tracked: **Bharat Mor** | Class: **12-Science**")
                st.metric(label="Overall Syllabus Progress", value="74%", delta="8% from last month")
                
            elif menu == "Attendance Log":
                st.subheader("🗓️ Digital Attendance Logs")
                st.success("Current Month Attendance Metric: **94.2%** (Target Cleared)")
                st.dataframe({
                    "Date Tracking": ["Aug 3, 2026", "Aug 2, 2026", "Aug 1, 2026"],
                    "Status": ["Present", "Present", "Excused Absence"],
                    "Timestamp Check": ["09:02 AM", "08:55 AM", "N/A"]
                }, use_container_width=True)
                
            elif menu == "Performance Metrics":
                st.subheader("📊 Examination Grade Analytical breakdown")
                col1, col2 = st.columns(2)
                col1.metric("Mathematics Mock Evaluation", "88/100", "+4% gain")
                col2.metric("Physics Assessment Quiz", "42/50", "-2% drop")
                st.text_area("Instructor Guidance Notes:", value="Bharat is demonstrating rapid analytical growth in calculus modules. Minor calculation errors noted in physics formulas.", disabled=True)

        # STUDENT PATHWAY
        else:
            menu = st.sidebar.radio("Learning Track", ["Home Feed", "Physics Lecture", "Chemistry Lecture", "Mathematics Lecture"])
            
            if menu == "Home Feed":
                st.subheader("Student Academic Desk")
                st.warning("📢 Announcement: Next Integration Chapter Assessment starts Sunday morning at 10 AM IST.")
                
            elif "Lecture" in menu:
                st.subheader(f"📖 Stream Track: {menu}")
                st.markdown("#### Topic Chapter 1 Foundation Module")
                st.video("https://youtube.com")
                st.write("")
                st.download_button(
                    label="📥 Download Structured Class Workbook (PDF)", 
                    data="Class Notes Material Data Pipeline.", 
                    file_name="Chapter_1_Notes.pdf", 
                    use_container_width=True
                )
