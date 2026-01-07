# To-Do App

# Streamlit To-Do App

## Features

- User authentication (register/login)
- Persistent tasks using SQLite
- Categories, priorities, and due dates for tasks
- Search and filter tasks
- Custom UI styling (see custom.css)
- Unit and integration tests

## Setup

1. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the app**
   ```bash
   streamlit run app.py --server.headless true
   ```

3. **(Optional) Use a Python venv**
   ```bash
   python -m venv venv
   ```

## Testing

Run all tests with:
```bash
pytest
```

## Deployment

- App is ready for deployment on Streamlit Cloud, Heroku, or AWS.
- For production, consider using PostgreSQL and environment variables for secrets.

## References

- Main logic: [app.py](app.py)
- Database logic: [db.py](db.py)
- Custom styles: [custom.css](custom.css)
- Tests: [test_db.py](test_db.py), [test_app.py](test_app.py)

## Notes

- All changes are compatible with the original Streamlit structure.
- No external frameworks added beyond Streamlit and pytest.