from flask import Blueprint, render_template, request, redirect, url_for

main_bp = Blueprint("main", __name__)


@main_bp.get("/")
def index():
    return render_template("index.html")


@main_bp.get("/demo")
def demo():
    return render_template("demo.html")


@main_bp.post("/lead")
def lead():
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    company = request.form.get("company", "").strip()

    # Пока без БД: имитация обработки заявки.
    # Позже сюда легко добавить сохранение в SQLite или отправку в Telegram.

    if not name or not email:
        return redirect(url_for("main.index"))

    return redirect(url_for("main.thanks", name=name))


@main_bp.get("/thanks")
def thanks():
    name = request.args.get("name", "").strip() or "друг"
    return render_template("thanks.html", name=name)