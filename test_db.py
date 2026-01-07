import pytest
from db import init_db, add_user, get_user, add_task, get_tasks, update_task, delete_task

@pytest.fixture(scope="module", autouse=True)
def setup_db():
    init_db()
    yield

@pytest.fixture
def user():
    username = "testuser"
    password = "testpass"
    user_id = add_user(username, password)
    return user_id

def test_user_login(user):
    assert get_user("testuser", "testpass") == user
    assert get_user("wrong", "wrong") is None

def test_add_and_get_task(user):
    add_task(user, "Test Task", "Work", "High", "2026-01-08")
    tasks = get_tasks(user)
    assert any(t["task"] == "Test Task" for t in tasks)

def test_update_task(user):
    add_task(user, "Complete Me", "Personal", "Low", "2026-01-09")
    tasks = get_tasks(user)
    task_id = next(t["id"] for t in tasks if t["task"] == "Complete Me")
    update_task(task_id, True)
    tasks = get_tasks(user)
    assert next(t for t in tasks if t["id"] == task_id)["completed"] is True

def test_delete_task(user):
    add_task(user, "Delete Me", "Other", "Medium", "2026-01-10")
    tasks = get_tasks(user)
    task_id = next(t["id"] for t in tasks if t["task"] == "Delete Me")
    delete_task(task_id)
    tasks = get_tasks(user)
    assert not any(t["id"] == task_id for t in tasks)
