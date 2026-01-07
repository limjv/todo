import streamlit
import pytest
from db import init_db, add_user, add_task, get_tasks

# Integration test: simulate user and task flow
@pytest.fixture(scope="module", autouse=True)
def setup_db():
    init_db()
    yield

@pytest.fixture
def user():
    username = "uiuser"
    password = "uipass"
    user_id = add_user(username, password)
    return user_id

def test_task_flow(user):
    add_task(user, "UI Task", "Work", "High", "2026-01-11")
    tasks = get_tasks(user)
    assert any(t["task"] == "UI Task" for t in tasks)
    # Simulate UI filter
    filtered = [t for t in tasks if t["category"] == "Work" and t["priority"] == "High"]
    assert len(filtered) > 0
