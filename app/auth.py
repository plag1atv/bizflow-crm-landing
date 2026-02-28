from flask import Blueprint, render_template, request, redirect, url_for, session
from werkzeug.security import generate_password_hash, check_password_hash

from .db import get_db

auth_bp = Blueprint("auth", __name__)


@auth_bp.get("/register")
def register_page():
    return render_template("register.html")


@auth_bp.post("/register")
def register_submit():
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip().lower()
    company = request.form.get("company", "").strip()
    password = request.form.get("password", "")
    password2 = request.form.get("password2", "")

    error = None
    if not name or not email or not password:
        error = "Заполните имя, email и пароль."
    elif password != password2:
        error = "Пароли не совпадают."
    elif len(password) < 6:
        error = "Пароль должен быть минимум 6 символов."

    if error:
        return render_template("register.html", error=error, name=name, email=email, company=company)

    db = get_db()

    # Проверка email на уникальность
    exists = db.execute("SELECT id FROM users WHERE email = ?", (email,)).fetchone()
    if exists:
        return render_template("register.html", error="Пользователь с таким email уже существует.", name=name, email=email, company=company)

    password_hash = generate_password_hash(password)

    db.execute(
        "INSERT INTO users (name, email, company, password_hash) VALUES (?, ?, ?, ?)",
        (name, email, company, password_hash),
    )
    db.commit()

    # Автовход после регистрации
    user = db.execute("SELECT id, name, email, company FROM users WHERE email = ?", (email,)).fetchone()
    session["user_id"] = user["id"]
    session["user_name"] = user["name"]

    return redirect(url_for("auth.profile"))


@auth_bp.get("/login")
def login_page():
    return render_template("login.html")


@auth_bp.post("/login")
def login_submit():
    email = request.form.get("email", "").strip().lower()
    password = request.form.get("password", "")

    error = None
    if not email or not password:
        error = "Введите email и пароль."

    if error:
        return render_template("login.html", error=error, email=email)

    db = get_db()
    user = db.execute("SELECT * FROM users WHERE email = ?", (email,)).fetchone()

    if not user or not check_password_hash(user["password_hash"], password):
        return render_template("login.html", error="Неверный email или пароль.", email=email)

    session["user_id"] = user["id"]
    session["user_name"] = user["name"]

    return redirect(url_for("auth.profile"))


@auth_bp.get("/logout")
def logout():
    session.clear()
    return redirect(url_for("main.index"))


@auth_bp.get("/profile")
def profile():
    user_id = session.get("user_id")
    if not user_id:
        return redirect(url_for("auth.login_page"))

    db = get_db()
    user = db.execute(
        "SELECT id, name, email, company, created_at FROM users WHERE id = ?",
        (user_id,),
    ).fetchone()

    if not user:
        session.clear()
        return redirect(url_for("auth.login_page"))

    return render_template("profile.html", user=user)