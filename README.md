# Subscription Tracker

Automatic renewal reminders and spend analytics for your subscriptions.

![API documentation](docs/api-docs.png)

## Problem
People forget about subscription renewals and end up paying for services they no longer use. This app reminds users before each renewal and shows where their money goes.

## Features
- [x] Add, list, edit, and delete subscriptions through a REST API with input validation
- [x] PostgreSQL database with versioned migrations
- [x] Automated API tests
- [ ] User sign up and login
- [ ] Email reminders before renewal (7, 3, and 1 days)
- [ ] Dashboard with upcoming renewals and monthly/yearly spend
- [ ] CSV import and recurring-charge detection

## Tech stack
- **Backend:** FastAPI (Python), Pydantic
- **Database:** PostgreSQL (Neon), SQLAlchemy, Alembic
- **Testing:** pytest
- **Planned:** React, Docker, GitHub Actions

## API endpoints
| Method | Path | Description |
|---|---|---|
| POST | `/users` | Create a user |
| POST | `/subscriptions` | Add a subscription |
| GET | `/subscriptions?user_id=1` | List a user's subscriptions, soonest renewal first |
| GET | `/subscriptions/{id}` | Get one subscription |
| PATCH | `/subscriptions/{id}` | Edit a subscription |
| DELETE | `/subscriptions/{id}` | Delete a subscription |

## Run locally
```bash
git clone <repo-url>
cd <repo-folder>/backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env        # then add your own database URL
alembic upgrade head
uvicorn app.main:app --reload
```
Open http://127.0.0.1:8000/docs for the interactive API docs.

## Run tests
```bash
cd backend
pytest -v
```

## Status
In development. Week 1 (backend foundation) complete. Next: authentication and a React frontend.