
import streamlit as st

from auth import register_student, login_student

from student_data import (
    add_study_session,
    save_student_mark,
    get_student_study_logs,
    get_student_marks
)

from src.cleaning import clean_study_logs, clean_marks

from src.analytics import (
    calculate_cramming_index,
    calculate_readiness
)

from src.viz import (
    study_hours_chart,
    marks_vs_study_chart,
    study_spacing_chart,
    focus_chart,
    weekly_planner_chart,
    readiness_chart
)


# --------------------------------------------------
# PAGE SETTINGS
# --------------------------------------------------

st.set_page_config(
    page_title="StudySpark | Your Study Space",
    page_icon="🧁",
    layout="wide"
)


# --------------------------------------------------
# PASTEL RAINBOW STYLING
# --------------------------------------------------

st.markdown("""
<style>

/* Main background */
.stApp {
    background: linear-gradient(
        135deg,
        #fff7fb 0%,
        #f5f0ff 35%,
        #f0faff 70%,
        #fff9ed 100%
    );
    color: #51465d;
}

/* Main content spacing */
.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1200px;
}

/* Main headings */
h1 {
    color: #9874c5 !important;
    font-weight: 800 !important;
}

h2 {
    color: #b47ba9 !important;
    font-weight: 750 !important;
}

h3 {
    color: #7898bb !important;
    font-weight: 700 !important;
}

/* Paragraphs */
p, label, .stMarkdown {
    color: #65596e;
}

/* Buttons */
.stButton > button,
.stFormSubmitButton > button {
    background: linear-gradient(
        110deg,
        #d9c5f5,
        #f5c9df,
        #c8e5f5
    ) !important;
    color: #554365 !important;
    border: 1px solid #eadcf7 !important;
    border-radius: 15px !important;
    padding: 0.65rem 1.2rem !important;
    font-weight: 700 !important;
    transition: all 0.2s ease-in-out;
}

/* Button hover */
.stButton > button:hover,
.stFormSubmitButton > button:hover {
    transform: translateY(-2px);
    border: 1px solid #c8a9e8 !important;
    box-shadow: 0 5px 15px #d9c5f580 !important;
}

/* Input boxes */
.stTextInput input,
.stNumberInput input,
.stDateInput input {
    background-color: #fffaff !important;
    border: 1px solid #e8d8f3 !important;
    border-radius: 12px !important;
    color: #51465d !important;
}

/* Form and card containers */
[data-testid="stForm"],
[data-testid="stMetric"] {
    background: rgba(255, 255, 255, 0.82);
    border: 1px solid #eee1f5;
    border-radius: 18px;
    padding: 18px;
    box-shadow: 0 4px 15px #d9c5f522;
}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {
    gap: 12px;
}

.stTabs [data-baseweb="tab"] {
    background: #f4eafa;
    border-radius: 12px;
    padding: 10px 18px;
}

/* Success messages */
[data-testid="stAlert"] {
    border-radius: 14px;
}

/* Dataframes */
[data-testid="stDataFrame"] {
    border: 1px solid #eadcf7;
    border-radius: 14px;
    overflow: hidden;
}

/* Dividers */
hr {
    border-color: #eadcf7 !important;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: #f6edff;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# CHART STYLING
# --------------------------------------------------

def style_chart(fig):

    fig.update_layout(
        template="plotly_white",
        colorway=[
            "#D9B8F0",
            "#F4BFD5",
            "#B9DDF2",
            "#BFE5D0",
            "#F7DDAA",
            "#C7C5F2"
        ],
        paper_bgcolor="rgba(255,255,255,0)",
        plot_bgcolor="rgba(255,255,255,0.75)",
        font=dict(
            family="Arial",
            color="#65596e",
            size=13
        ),
        title_font=dict(
            color="#9874c5",
            size=19
        ),
        margin=dict(l=25, r=25, t=55, b=25)
    )

    return fig


# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "student" not in st.session_state:
    st.session_state.student = None


# --------------------------------------------------
# APP HEADER
# --------------------------------------------------

st.markdown("""
<div style="
    background: linear-gradient(
        110deg,
        #f8dcec,
        #e8ddfb,
        #d9edfa,
        #ddf2e3
    );
    padding: 28px;
    border-radius: 24px;
    text-align: center;
    margin-bottom: 25px;
">
    <div style="font-size: 42px;">🧁🌈📚</div>
    <h1 style="color:#8869ae !important; margin-bottom:5px;">
        StudySpark
    </h1>
    <p style="font-size:17px; color:#65536f;">
        Your little corner of academic productivity ✨
    </p>
</div>
""", unsafe_allow_html=True)


# --------------------------------------------------
# LOGIN AND REGISTRATION
# --------------------------------------------------

if st.session_state.student is None:

    st.markdown(
        "<h2 style='text-align:center;'>Welcome to your study space 💗</h2>",
        unsafe_allow_html=True
    )

    login_tab, register_tab = st.tabs(
        ["🔐 Login", "🌷 Create Account"]
    )

    with login_tab:

        st.subheader("Welcome back!")

        username = st.text_input(
            "Username",
            key="login_username"
        )

        password = st.text_input(
            "Password",
            type="password",
            key="login_password"
        )

        if st.button(
            "Login ✨",
            key="login_button",
            type="primary"
        ):

            if not username or not password:
                st.warning("Please enter your username and password.")

            else:
                student = login_student(username, password)

                if student:
                    st.session_state.student = student
                    st.rerun()

                else:
                    st.error("Incorrect username or password.")

    with register_tab:

        st.subheader("Create your study account 🌸")

        new_username = st.text_input(
            "Choose a username",
            key="register_username"
        )

        new_password = st.text_input(
            "Create a password",
            type="password",
            key="register_password"
        )

        confirm_password = st.text_input(
            "Confirm your password",
            type="password",
            key="confirm_password"
        )

        if st.button(
            "Create Account 🧁",
            key="register_button",
            type="primary"
        ):

            if new_password != confirm_password:
                st.error("Your passwords do not match.")

            else:
                success, message = register_student(
                    new_username,
                    new_password
                )

                if success:
                    st.success(message)
                    st.info("Now go to Login and enter your details.")

                else:
                    st.error(message)


# --------------------------------------------------
# STUDENT DASHBOARD
# --------------------------------------------------

else:

    student = st.session_state.student
    student_id = student["id"]

    st.markdown(
        f"""
        <div style="
            background:#ffffffc9;
            padding:20px;
            border-radius:18px;
            border:1px solid #eadcf7;
            margin-bottom:20px;
        ">
            <h2>Hey, {student['name']}! 🌷</h2>
            <p>Your progress matters. Keep learning, one day at a time!</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    if st.button("Logout", key="logout_button"):
        st.session_state.student = None
        st.rerun()

    st.divider()

    # ----------------------------------------------
    # STUDY SESSION FORM
    # ----------------------------------------------

    st.header("📖 Your Study Journal")

    st.write("Record your study sessions and track your habits.")

    with st.form("study_form"):

        subject = st.text_input("📚 Subject Name")

        study_date = st.date_input("📅 Study Date")

        duration = st.number_input(
            "⏳ Study Duration (minutes)",
            min_value=1,
            max_value=1440,
            value=60
        )

        focus = st.slider(
            "🧠 How focused were you?",
            min_value=1,
            max_value=10,
            value=7
        )

        distractions = st.number_input(
            "🔔 Number of Distractions",
            min_value=0,
            value=0
        )

        submit_study = st.form_submit_button(
            "Save Study Session 💗",
            type="primary"
        )

        if submit_study:

            if not subject.strip():
                st.error("Please enter a subject name.")

            else:

                add_study_session(
                    student_id,
                    subject,
                    study_date,
                    duration,
                    focus,
                    distractions
                )

                st.success("Study session saved successfully! 🎉")
                st.rerun()

    st.divider()

    # ----------------------------------------------
    # MARKS FORM
    # ----------------------------------------------

    st.header("📝 Your Academic Marks")

    st.write("Enter your subject marks to track your academic progress.")

    with st.form("marks_form"):

        mark_subject = st.text_input("📘 Subject Name")

        marks = st.number_input(
            "Your Marks",
            min_value=0.0,
            max_value=100.0,
            value=75.0
        )

        credits = st.number_input(
            "Subject Credits",
            min_value=0,
            max_value=10,
            value=3
        )

        submit_marks = st.form_submit_button(
            "Save Marks 🌈",
            type="primary"
        )

        if submit_marks:

            if not mark_subject.strip():
                st.error("Please enter a subject name.")

            else:

                save_student_mark(
                    student_id,
                    mark_subject,
                    marks,
                    credits
                )

                st.success("Your marks have been saved! 💜")
                st.rerun()

    st.divider()

    # ----------------------------------------------
    # PERSONAL ANALYTICS
    # ----------------------------------------------

    st.header("📊 Your Study Analytics")

    st.write(
        "A little look at your learning journey. "
        "Your data, your progress! ✨"
    )

    study_data = get_student_study_logs(student_id)
    marks_data = get_student_marks(student_id)

    study_data = clean_study_logs(study_data)
    marks_data = clean_marks(marks_data)

    if study_data.empty:

        st.info(
            "Your study dashboard is waiting! "
            "Add your first study session above. 🌷"
        )

    else:

        total_hours = (
            study_data["duration_minutes"].sum() / 60
        )

        average_focus = study_data["focus_level"].mean()

        cramming = calculate_cramming_index(study_data)

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "⏰ Total Study Hours",
            f"{total_hours:.1f}"
        )

        col2.metric(
            "🧠 Average Focus",
            f"{average_focus:.1f}/10"
        )

        col3.metric(
            "📚 Cramming Index",
            f"{cramming:.1f}%"
        )

        st.subheader("🌈 Study Hours Analysis")

        st.plotly_chart(
            style_chart(study_hours_chart(study_data)),
            use_container_width=True
        )

        st.subheader("🧠 Focus Analysis")

        st.plotly_chart(
            style_chart(focus_chart(study_data)),
            use_container_width=True
        )

        st.subheader("🌸 Study Spacing")

        st.plotly_chart(
            style_chart(study_spacing_chart(study_data)),
            use_container_width=True
        )

        st.subheader("🗓️ Weekly Study Planner")

        st.plotly_chart(
            style_chart(weekly_planner_chart(study_data)),
            use_container_width=True
        )

        st.subheader("Your Study Records")

        st.dataframe(
            study_data,
            use_container_width=True
        )

    # ----------------------------------------------
    # EXAM READINESS
    # ----------------------------------------------

    st.divider()

    st.header("🎓 Exam Readiness")

    if marks_data.empty:

        st.info("Add your subject marks to see your results. 💗")

    else:

        st.subheader("Your Marks")

        st.dataframe(
            marks_data,
            use_container_width=True
        )

        if study_data.empty:

            st.info(
                "Add study sessions to calculate your exam readiness."
            )

        else:

            readiness = calculate_readiness(
                study_data,
                marks_data
            )

            st.plotly_chart(
                style_chart(
                    readiness_chart(study_data, marks_data)
                ),
                use_container_width=True
            )

            st.dataframe(
                readiness,
                use_container_width=True
            )

            average_readiness = (
                readiness["readiness_score"].mean()
            )

            st.metric(
                "🌟 Average Exam Readiness",
                f"{average_readiness:.1f}/100"
            )

    # ----------------------------------------------
    # FOOTER
    # ----------------------------------------------

    st.markdown("""
    <div style="
        background:linear-gradient(
            110deg,
            #f8dcec,
            #e8ddfb,
            #d9edfa
        );
        padding:18px;
        border-radius:18px;
        text-align:center;
        margin-top:35px;
    ">
        <h3 style="color:#8869ae !important;">
            Keep growing, keep glowing! ✨
        </h3>
        <p>Made with 💗 for your learning journey.</p>
        <p>StudySpark 🧁</p>
    </div>
    """, unsafe_allow_html=True)
