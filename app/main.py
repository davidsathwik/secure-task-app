from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from .models import Task, User
from . import db
from .auth import login_required, get_current_user

main_bp = Blueprint("main", __name__)

@main_bp.route("/")
def index():
    user = get_current_user()
    if not user:
        return redirect(url_for("auth.login"))
    tasks = Task.query.filter_by(user_id=user.id).order_by(Task.created_at.desc()).all()
    return render_template("index.html", user=user, tasks=tasks)

@main_bp.route("/create", methods=["POST"])
@login_required
def create_task():
    title = request.form.get("title", "").strip()
    description = request.form.get("description", "").strip()
    if not title:
        flash("Title is required.", "danger")
    else:
        t = Task(title=title, description=description, user_id=session["user_id"])
        db.session.add(t)
        db.session.commit()
        flash("Task created.", "success")
    return redirect(url_for("main.index"))

@main_bp.route("/toggle/<int:task_id>")
@login_required
def toggle(task_id):
    t = Task.query.filter_by(id=task_id, user_id=session["user_id"]).first_or_404()
    t.completed = not t.completed
    db.session.commit()
    return redirect(url_for("main.index"))

@main_bp.route("/delete/<int:task_id>", methods=["POST"])
@login_required
def delete(task_id):
    t = Task.query.filter_by(id=task_id, user_id=session["user_id"]).first_or_404()
    db.session.delete(t)
    db.session.commit()
    flash("Task deleted.", "info")
    return redirect(url_for("main.index"))
