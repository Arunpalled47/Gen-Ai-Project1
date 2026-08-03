# pyrefly: ignore [missing-import]
from flask import Blueprint, jsonify, render_template, request

from .models import get_recent_contacts, save_contact

main_bp = Blueprint("main", __name__)


@main_bp.route("/")
def home():
    return render_template("home.html", active="home")


@main_bp.route("/about")
def about():
    return render_template("about.html", active="about")


@main_bp.route("/projects")
def projects():
    return render_template("projects.html", active="projects")


@main_bp.route("/certification")
def certification():
    return render_template("certification.html", active="certification")


@main_bp.route("/skills")
def skills():
    return render_template("skills.html", active="skills")


@main_bp.route("/achievements")
def achievements():
    return render_template("achievements.html", active="achievements")


@main_bp.route("/contact")
def contact():
    recent_contacts = get_recent_contacts(5)
    return render_template("contact.html", active="contact", recent_contacts=recent_contacts)


@main_bp.route("/api/contact", methods=["GET", "POST"])
def api_contact():
    if request.method == "GET":
        contacts = get_recent_contacts(20)
        contacts_list = [
            {
                "id": c["id"],
                "name": c["name"],
                "email": c["email"],
                "subject": c["subject"],
                "message": c["message"],
                "created_at": c["created_at"],
            }
            for c in contacts
        ]
        return jsonify({"success": True, "contacts": contacts_list})

    payload = request.get_json(silent=True) or request.form

    name = (payload.get("name") or "").strip()
    email = (payload.get("email") or "").strip()
    subject = (payload.get("subject") or "").strip()
    message = (payload.get("message") or "").strip()

    if not all([name, email, subject, message]):
        return jsonify({"success": False, "message": "Please fill out all fields."}), 400

    contact_id = save_contact(name, email, subject, message)
    return jsonify({
        "success": True,
        "message": "Thank you! Your message has been sent successfully.",
        "contact": {
            "id": contact_id,
            "name": name,
            "email": email,
            "subject": subject,
            "message": message
        }
    })

