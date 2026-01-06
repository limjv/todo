# Copilot Instructions for To-Do App

## Project Overview
- This is a simple Streamlit-based to-do application in Python.
- All logic is contained in `app.py`.
- Tasks are managed in Streamlit's `session_state` and are not persisted beyond the session.

## Key Patterns & Conventions
- **Task Management**: Tasks are stored as a list of dicts in `st.session_state.tasks`, each with `task` (str) and `completed` (bool).
- **Adding Tasks**: Use the text input with `on_change=add_task` to add new tasks. The `add_task()` function appends a new dict to the tasks list.
- **Deleting Tasks**: Each task row has a "Delete" button. The `delete_task(index)` function removes the task at the given index and triggers `st.rerun()` to refresh the UI.
- **Marking Complete**: Each task is shown with a checkbox. Toggling the checkbox updates the `completed` field in the task dict.
- **UI Layout**: Uses Streamlit columns to align task name, delete button, and status icon.

## Developer Workflows
- **Run the app**: `streamlit run app.py --server.headless true`
- **Dependencies**: Only `streamlit` is required. Install with `pip install streamlit`.
- **Virtual Environment**: Recommended to use a Python venv (`python -m venv venv`).
- **No tests or build scripts**: There are no automated tests or build steps.

## Examples
- To add a new feature, define a function and trigger it via Streamlit UI callbacks (e.g., `on_change`, `on_click`).
- To persist tasks beyond the session, integrate with a file or database (not currently implemented).

## References
- Main logic: [app.py](../app.py)
- Setup & usage: [README.md](../README.md)

## Do Not
- Do not add frameworks or dependencies beyond Streamlit without user approval.
- Do not introduce persistent storage unless explicitly requested.
- Do not split logic into multiple files unless the project grows significantly.
