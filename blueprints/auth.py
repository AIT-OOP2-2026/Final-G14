
from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user
from werkzeug.security import generate_password_hash, check_password_hash

from models import User


auth_bp = Blueprint("auth", __name__, url_prefix="/auth")


# ========================================
# 新規ユーザー登録
# ========================================

@auth_bp.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        # フォームから入力値を取得
        username = request.form.get("username", "").strip()
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "")
        password_confirm = request.form.get("password_confirm", "")
        university = request.form.get("university", "").strip()
        department = request.form.get("department", "").strip()
        grade = request.form.get("grade", "")

        # 未入力チェック
        if not all([
            username,
            email,
            password,
            password_confirm,
            university,
            department,
            grade
        ]):
            flash("すべての項目を入力してください。", "error")
            return render_template("auth/register.html")

        # パスワード確認
        if password != password_confirm:
            flash("パスワードが一致しません。", "error")
            return render_template("auth/register.html")

        if len(password) < 8:
            flash("パスワードは8文字以上にしてください。", "error")
            return render_template("auth/register.html")

        # 学年の入力確認
        try:
            grade = int(grade)
            if grade not in [1, 2, 3, 4]:
                raise ValueError
        except ValueError:
            flash("学年は1〜4の数字を入力してください。", "error")
            return render_template("auth/register.html")

        # メールアドレスの重複確認
        if User.select().where(User.email == email).exists():
            flash("このメールアドレスはすでに登録されています。", "error")
            return render_template("auth/register.html")

        # パスワードをハッシュ化
        password_hash = generate_password_hash(password)

        # ユーザーをデータベースに登録
        User.create(
            username=username,
            email=email,
            password_hash=password_hash,
            university=university,
            department=department,
            grade=grade
        )

        flash("ユーザー登録が完了しました。ログインしてください。", "success")

        return redirect(url_for("auth.login"))

    return render_template("auth/register.html")


# ========================================
# ログイン
# ========================================

@auth_bp.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form.get("email", "").strip()
        password = request.form.get("password", "")

        user = User.get_or_none(User.email == email)

        if user is None or not check_password_hash(
            user.password_hash, password
        ):
            flash("メールアドレスまたはパスワードが正しくありません。", "error")
            return render_template("auth/login.html")

        login_user(user)

        flash("ログインしました。", "success")

        return redirect(url_for("index"))

    return render_template("auth/login.html")


# ========================================
# ログアウト
# ========================================

@auth_bp.route("/logout")
def logout():

    logout_user()

    flash("ログアウトしました。", "success")

    return redirect(url_for("index"))
