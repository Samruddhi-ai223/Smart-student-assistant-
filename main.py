import streamlit as st
import sqlite3

# -----------------------------------
# PAGE SETTINGS
# -----------------------------------

st.set_page_config(
    page_title="Smart Student Assistant",
    page_icon="🎓",
    layout="wide"
)

# -----------------------------------
# DATABASE CONNECTION
# -----------------------------------

conn = sqlite3.connect(
    "student_data.db",
    check_same_thread=False
)

cursor = conn.cursor()

# Create Notes Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS notes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    subject TEXT NOT NULL,
    content TEXT NOT NULL
)
""")

# Create Tasks Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    subject TEXT NOT NULL,
    task TEXT NOT NULL,
    deadline TEXT NOT NULL
)
""")

conn.commit()


# -----------------------------------
# SIDEBAR MENU
# -----------------------------------

st.sidebar.title("🎓 Smart Student Assistant")

menu = st.sidebar.radio(
    "Choose a Section",
    [
        "Home",
        "Dashboard",
        "Attendance Tracker",
        "Study Planner",
        "Notes Manager",
        "AI Study Assistant"
    ]
)


# -----------------------------------
# HOME PAGE
# -----------------------------------

if menu == "Home":

    st.title("🎓 Smart Student Assistant")

    st.subheader("Welcome to Your Personal Study Assistant!")

    st.write(
        "Manage your attendance, notes and study tasks "
        "in one place."
    )

    st.divider()

    student_name = st.text_input(
        "Enter Your Name"
    )

    if st.button("Get Started"):

        if student_name.strip():

            st.success(
                f"Welcome, {student_name}! 🎉"
            )

        else:

            st.warning(
                "Please enter your name."
            )

    st.divider()

    st.subheader("✨ Features of Our Application")

    col1, col2 = st.columns(2)

    with col1:

        st.info("📊 Attendance Tracker")

        st.info("📚 Study Planner")

    with col2:

        st.info("📝 Notes Manager")

        st.info("🤖 AI Study Assistant")


# -----------------------------------
# DASHBOARD
# -----------------------------------

elif menu == "Dashboard":

    st.title("📊 Student Dashboard")

    cursor.execute(
        "SELECT COUNT(*) FROM notes"
    )

    total_notes = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM tasks"
    )

    total_tasks = cursor.fetchone()[0]

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "📝 Total Notes",
            total_notes
        )

    with col2:

        st.metric(
            "📚 Total Study Tasks",
            total_tasks
        )

    st.divider()

    st.subheader("🎯 Your Study Progress")

    st.success(
        "Keep learning and stay consistent!"
    )


# -----------------------------------
# ATTENDANCE TRACKER
# -----------------------------------

elif menu == "Attendance Tracker":

    st.title("📊 Attendance Tracker")

    total_classes = st.number_input(
        "Enter Total Classes",
        min_value=1,
        value=1,
        step=1
    )

    attended_classes = st.number_input(
        "Enter Attended Classes",
        min_value=0,
        value=0,
        step=1
    )

    if st.button("Calculate Attendance"):

        if attended_classes <= total_classes:

            percentage = (
                attended_classes / total_classes
            ) * 100

            st.metric(
                "Attendance Percentage",
                f"{percentage:.2f}%"
            )

            if percentage >= 75:

                st.success(
                    "Your attendance is above 75%! 🎉"
                )

            else:

                st.warning(
                    "Your attendance is below 75%."
                )

        else:

            st.error(
                "Attended classes cannot exceed total classes."
            )


# -----------------------------------
# STUDY PLANNER
# -----------------------------------

elif menu == "Study Planner":

    st.title("📚 Study Planner")

    with st.form("study_form"):

        subject = st.text_input(
            "Enter Subject Name"
        )

        task = st.text_input(
            "What do you need to study?"
        )

        deadline = st.date_input(
            "Select Study Date"
        )

        submitted = st.form_submit_button(
            "Add Study Task"
        )

        if submitted:

            if subject.strip() and task.strip():

                cursor.execute(
                    """
                    INSERT INTO tasks
                    (subject, task, deadline)
                    VALUES (?, ?, ?)
                    """,
                    (
                        subject.strip(),
                        task.strip(),
                        str(deadline)
                    )
                )

                conn.commit()

                st.success(
                    "Study task added successfully! 🎉"
                )

            else:

                st.warning(
                    "Please enter both subject and task."
                )

    st.divider()

    st.subheader("📖 My Study Tasks")

    cursor.execute(
        """
        SELECT id, subject, task, deadline
        FROM tasks
        ORDER BY id DESC
        """
    )

    saved_tasks = cursor.fetchall()

    if saved_tasks:

        for item in saved_tasks:

            with st.container(border=True):

                st.subheader(
                    f"Task {item[0]}"
                )

                st.write(
                    f"**Subject:** {item[1]}"
                )

                st.write(
                    f"**Task:** {item[2]}"
                )

                st.write(
                    f"**Deadline:** {item[3]}"
                )

                if st.button(
                    "🗑️ Delete Task",
                    key=f"delete_task_{item[0]}"
                ):

                    cursor.execute