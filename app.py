import streamlit as st

# Title
st.title("To-Do App")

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