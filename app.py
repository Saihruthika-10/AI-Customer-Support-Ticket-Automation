import os
from flask import Flask, render_template, request, redirect, url_for, flash
from dotenv import load_dotenv
from utils.ticket_engine import classify_ticket, suggest_reply

load_dotenv()
app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY", "change-this-development-key")

# Demo storage only: tickets reset when the application restarts.
tickets = []
next_ticket_id = 1

@app.route("/", methods=["GET"])
def dashboard():
    counts = {
        "total": len(tickets),
        "open": sum(t["status"] == "Open" for t in tickets),
        "in_progress": sum(t["status"] == "In Progress" for t in tickets),
        "resolved": sum(t["status"] == "Resolved" for t in tickets),
    }
    return render_template("dashboard.html", tickets=tickets, counts=counts)

@app.route("/tickets/new", methods=["GET", "POST"])
def new_ticket():
    global next_ticket_id
    if request.method == "POST":
        customer = request.form.get("customer", "").strip()
        subject = request.form.get("subject", "").strip()
        description = request.form.get("description", "").strip()
        if not customer or not subject or not description:
            flash("Please complete all fields.", "error")
            return render_template("new_ticket.html")
        category, priority = classify_ticket(subject + " " + description)
        ticket = {
            "id": next_ticket_id,
            "customer": customer,
            "subject": subject,
            "description": description,
            "category": category,
            "priority": priority,
            "status": "Open",
            "suggested_reply": suggest_reply(category, description),
        }
        tickets.insert(0, ticket)
        next_ticket_id += 1
        return redirect(url_for("ticket_detail", ticket_id=ticket["id"]))
    return render_template("new_ticket.html")

@app.route("/tickets/<int:ticket_id>", methods=["GET", "POST"])
def ticket_detail(ticket_id):
    ticket = next((item for item in tickets if item["id"] == ticket_id), None)
    if ticket is None:
        flash("Ticket not found. Demo tickets are stored only while the app is running.", "error")
        return redirect(url_for("dashboard"))
    if request.method == "POST":
        status = request.form.get("status")
        if status in {"Open", "In Progress", "Resolved"}:
            ticket["status"] = status
        return redirect(url_for("ticket_detail", ticket_id=ticket_id))
    return render_template("ticket_detail.html", ticket=ticket)

if __name__ == "__main__":
    app.run(debug=os.getenv("FLASK_DEBUG", "false").lower() == "true")
