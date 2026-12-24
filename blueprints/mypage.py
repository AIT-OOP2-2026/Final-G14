
from flask import Blueprint, render_template
from flask_login import login_required, current_user


mypage_bp = Blueprint("mypage", __name__, url_prefix="/mypage")


# ========================================
# マイページ
# ========================================

@mypage_bp.route("/")
@login_required
def index():

    return render_template(
        "mypage/index.html",
        user=current_user
    )
