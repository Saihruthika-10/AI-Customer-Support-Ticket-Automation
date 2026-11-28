# Intelligent Customer Support Ticket Automation System

A beginner-friendly Flask web application that helps a support team create, categorize, prioritize, and track customer support tickets.

## Features
- Create customer support tickets.
- Categorize tickets using explainable keyword-based rules.
- Assign High, Medium, or Low priority using keyword rules.
- Track ticket status: Open, In Progress, and Resolved.
- Display a dashboard with ticket counts.
- Provide a suggested response template for an agent to review.
- Includes automated unit tests.

## Technology stack
Python, Flask, HTML, CSS, Jinja templates, and in-memory demo storage.

## Important implementation notes
- Ticket data is stored in memory and resets when the app restarts. A future version can use SQLite for persistent storage.
- Classification uses simple keyword rules, not a trained machine-learning model.
- Suggested replies are predefined templates, not AI-generated responses.
- This is a learning/demo application, not a production customer-support platform.
- Do not enter passwords, one-time passcodes, payment card data, or other sensitive information.

## Setup (Windows PowerShell)
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

## Run
```powershell
python app.py
```
Open http://127.0.0.1:5000 in your browser.

## Run tests
```powershell
python -m unittest discover -s tests -v
```

## Project structure
```text
app.py
utils/
  __init__.py
  ticket_engine.py
templates/
  base.html
  dashboard.html
  new_ticket.html
  ticket_detail.html
static/
  style.css
tests/
  test_ticket_engine.py
requirements.txt
.env.example
.gitignore
README.md
```

## Future improvements
- Persist tickets in SQLite.
- Add user authentication and agent roles.
- Add configurable categories and priority rules.
- Integrate an approved AI service for response drafting.
- Add pagination, search, and ticket analytics.
