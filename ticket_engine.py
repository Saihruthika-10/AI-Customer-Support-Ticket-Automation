"""Simple, explainable keyword-based ticket classification for the demo."""

CATEGORY_KEYWORDS = {
    "Billing": ["payment", "invoice", "refund", "charged", "billing", "subscription"],
    "Account Access": ["login", "password", "locked", "account", "sign in", "otp"],
    "Technical Issue": ["error", "bug", "crash", "not working", "failed", "slow", "issue"],
    "Service Request": ["request", "upgrade", "cancel", "change", "feature", "installation"],
}

URGENT_KEYWORDS = ["urgent", "immediately", "critical", "blocked", "cannot access", "security"]

def classify_ticket(text: str) -> tuple[str, str]:
    normalized = text.lower()
    scores = {
        category: sum(1 for keyword in keywords if keyword in normalized)
        for category, keywords in CATEGORY_KEYWORDS.items()
    }
    best_category = max(scores, key=scores.get)
    if scores[best_category] == 0:
        best_category = "General Inquiry"

    if any(word in normalized for word in URGENT_KEYWORDS):
        priority = "High"
    elif any(word in normalized for word in ["soon", "delay", "problem", "help"]):
        priority = "Medium"
    else:
        priority = "Low"
    return best_category, priority

def suggest_reply(category: str, description: str) -> str:
    """Return a draft response template; an agent must review it before sending."""
    templates = {
        "Billing": "Thank you for contacting us about your billing concern. We will review the transaction details and follow up with the next steps.",
        "Account Access": "Thank you for reporting the account access issue. Please do not share your password or one-time passcode. We will guide you through secure account recovery.",
        "Technical Issue": "Thank you for reporting this technical issue. Please share the steps to reproduce it and any error message, without including private information.",
        "Service Request": "Thank you for your request. Our support team will review the details and confirm the available options.",
        "General Inquiry": "Thank you for contacting support. We have received your message and will review it shortly.",
    }
    return templates.get(category, templates["General Inquiry"])
