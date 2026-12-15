
import streamlit as st

# ---------- 1. Page setup ----------
st.set_page_config(
    page_title="Student Task Manager",
    page_icon="📚",
    layout="centered"
)

# ---------- 2. Memory ----------
if "tasks" not in st.session_state:
    st.session_state.tasks = []

# ---------- 3. Sidebar ----------
with st.sidebar:
    st.header("📚 About")
    st.write("Student Task Manager helps students organize their daily activities.")
    st.write("Made for Buildathon 2.")
    st.divider()
    st.write("Stay organized and complete your goals!")

# ---------- 4. Title ----------
st.title("📚 Student Task Manager")
st.caption("Manage your daily tasks and track your progress easily.")

# ---------- 5. Inputs ----------
st.subheader("➕ Add a New Task")

task_name = st.text_input("Enter your task")
priority = st.selectbox(
    "Select Priority",
    ["High", "Medium", "Low"]
)

# ---------- 6. Action + Logic ----------
if st.button("Add Task", use_container_width=True):

    if task_name.strip():
        st.session_state.tasks.append({
            "name": task_name.strip(),
            "priority": priority,
            "completed": False
        })
        st.success("Task added successfully!")
        st.rerun()

    else:
        st.warning("Please enter a task.")

# ---------- 7. Output ----------
st.divider()
st.subheader("📊 Your Progress")

total = len(st.session_state.tasks)
completed = sum(
    task["completed"] for task in st.session_state.tasks
)
pending = total - completed

col1, col2, col3 = st.columns(3)

col1.metric("Total Tasks", total)
col2.metric("Completed", completed)
col3.metric("Pending", pending)

if total > 0:
    st.progress(completed / total)

st.divider()
st.subheader("📝 My Tasks")

if st.session_state.tasks:

    for index, task in enumerate(st.session_state.tasks):

        col1, col2 = st.columns([4, 1])

        with col1:
            checked = st.checkbox(
                f"{task['name']} ({task['priority']} Priority)",
                value=task["completed"],
                key=f"task_{index}"
            )

            if checked != task["completed"]:
                st.session_state.tasks[index]["completed"] = checked
                st.rerun()

        with col2:
            if st.button("🗑️", key=f"delete_{index}"):
                st.session_state.tasks.pop(index)
                st.rerun()

    if st.button("Clear All Tasks"):
        st.session_state.tasks = []
        st.rerun()

else:
    st.info("No tasks available. Add your first task!")

st.divider()
st.caption("Made with Python and Streamlit | Buildathon 2")
