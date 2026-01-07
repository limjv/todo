import streamlit as st
from db import init_db, add_task, get_tasks, update_task, delete_task, add_user, get_user

# Title
st.title("To-Do App")

# Initialize DB
init_db()

# Session state for user
if 'user_id' not in st.session_state:
    st.session_state.user_id = None

# Authentication
def login():
    username = st.session_state.login_username
    password = st.session_state.login_password
    user_id = get_user(username, password)
    if user_id:
        st.session_state.user_id = user_id
        st.session_state.login_error = ""
    else:
        st.session_state.login_error = "Invalid credentials."

def register():
    username = st.session_state.register_username
    password = st.session_state.register_password
    try:
        user_id = add_user(username, password)
        st.session_state.user_id = user_id
        st.session_state.register_error = ""
    except Exception:
        st.session_state.register_error = "Username already exists."

if st.session_state.user_id is None:
    st.header("Login")
    st.text_input("Username", key="login_username")
    st.text_input("Password", type="password", key="login_password")
    st.button("Login", on_click=login)
    if 'login_error' in st.session_state and st.session_state.login_error:
        st.error(st.session_state.login_error)
    st.header("Register")
    st.text_input("New Username", key="register_username")
    st.text_input("New Password", type="password", key="register_password")
    st.button("Register", on_click=register)
    if 'register_error' in st.session_state and st.session_state.register_error:
        st.error(st.session_state.register_error)
    st.stop()

# Load tasks for user
if 'tasks' not in st.session_state:
    st.session_state.tasks = get_tasks(st.session_state.user_id)

# Add task UI
with st.form("add_task_form"):
    task = st.text_input("Task")
    category = st.selectbox("Category", ["Work", "Personal", "Other"])
    priority = st.selectbox("Priority", ["High", "Medium", "Low"])
    due_date = st.date_input("Due Date")
    submitted = st.form_submit_button("Add Task")
    if submitted and task:
        add_task(st.session_state.user_id, task, category, priority, str(due_date))
        st.session_state.tasks = get_tasks(st.session_state.user_id)
        st.success("Task added!")

# Search and filter
search = st.text_input("Search tasks")
filter_category = st.selectbox("Filter by category", ["All", "Work", "Personal", "Other"])
filter_priority = st.selectbox("Filter by priority", ["All", "High", "Medium", "Low"])
filter_completed = st.selectbox("Show", ["All", "Completed", "Incomplete"])

def filter_tasks(tasks):
    filtered = tasks
    if search:
        filtered = [t for t in filtered if search.lower() in t["task"].lower()]
    if filter_category != "All":
        filtered = [t for t in filtered if t["category"] == filter_category]
    if filter_priority != "All":
        filtered = [t for t in filtered if t["priority"] == filter_priority]
    if filter_completed == "Completed":
        filtered = [t for t in filtered if t["completed"]]
    elif filter_completed == "Incomplete":
        filtered = [t for t in filtered if not t["completed"]]
    return filtered

# Display tasks
st.subheader("Your Tasks:")
tasks = filter_tasks(st.session_state.tasks)
for i, task in enumerate(tasks):
    col1, col2, col3, col4, col5, col6 = st.columns([0.3, 0.15, 0.15, 0.1, 0.15, 0.15])
    with col1:
        st.write(task["task"])
    with col2:
        st.write(task["category"])
    with col3:
        st.write(task["priority"])
    with col4:
        st.write(task["due_date"])
    with col5:
        if st.checkbox("Done", key=f"done_{task['id']}", value=task["completed"]):
            update_task(task["id"], True)
            st.session_state.tasks = get_tasks(st.session_state.user_id)
        else:
            update_task(task["id"], False)
            st.session_state.tasks = get_tasks(st.session_state.user_id)
    with col6:
        if st.button("Delete", key=f"delete_{task['id']}"):
            delete_task(task["id"])
            st.session_state.tasks = get_tasks(st.session_state.user_id)
            st.rerun()
    st.write("✅" if task["completed"] else "❌")

# Initialize session state for tasks
if 'tasks' not in st.session_state:
    st.session_state.tasks = []

# Function to add task
def add_task():
    task = st.session_state.new_task
    if task:
        st.session_state.tasks.append({"task": task, "completed": False})
        st.session_state.new_task = ""

# Function to delete task
def delete_task(index):
    del st.session_state.tasks[index]

# Input for new task
st.text_input("Add a new task:", key="new_task", on_change=add_task)

# Display tasks
st.subheader("Your Tasks:")
for i, task in enumerate(st.session_state.tasks):
    col1, col2, col3 = st.columns([0.7, 0.15, 0.15])
    with col1:
        if st.checkbox(task["task"], key=f"task_{i}", value=task["completed"]):
            task["completed"] = True
        else:
            task["completed"] = False
    with col2:
        if st.button("Delete", key=f"delete_{i}"):
            delete_task(i)
            st.rerun()
    with col3:
        st.write("✅" if task["completed"] else "❌")