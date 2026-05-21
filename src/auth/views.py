from flask import Blueprint, current_app, flash, redirect, render_template, request, url_for
from flask_login import current_user, login_user, logout_user
from werkzeug.security import check_password_hash

from auth.user import AdminUser

bp = Blueprint("auth", __name__)


def _safe_next_url() -> str | None:
    nxt = (
        request.args.get("next")
        if request.method == "GET"
        else request.form.get("next")
    )
    if not nxt or not nxt.startswith("/") or nxt.startswith("//"):
        return None
    return nxt


@bp.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(_safe_next_url() or url_for("admin.index"))

    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")
        cfg = current_app.config
        if username == cfg["ADMIN_USERNAME"] and check_password_hash(
            cfg["ADMIN_PASSWORD_HASH"], password
        ):
            login_user(AdminUser(), remember=request.form.get("remember") == "on")
            return redirect(_safe_next_url() or url_for("admin.index"))
        flash("Неверное имя пользователя или пароль", "error")

    return render_template("auth/login.html")


@bp.route("/logout", methods=["POST", "GET"])
def logout():
    logout_user()
    return redirect(url_for("auth.login"))
