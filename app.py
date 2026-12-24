
from flask import Flask
from flask_login import LoginManager

from config import Config
from db import initialize_database
from models import User

from blueprints.auth import auth_bp
from blueprints.textbook import textbook_bp
from blueprints.application import application_bp
from blueprints.request import request_bp
from blueprints.mypage import mypage_bp


# ========================================
# Flaskアプリケーションの生成
# ========================================

app = Flask(__name__)
app.config.from_object(Config)


# ========================================
# ログイン管理
# ========================================

login_manager = LoginManager()
login_manager.init_app(app)

login_manager.login_view = "auth.login"
login_manager.login_message = "ログインしてください。"
login_manager.login_message_category = "info"


@login_manager.user_loader
def load_user(user_id):
    try:
        return User.get_by_id(int(user_id))
    except User.DoesNotExist:
        return None


# ========================================
# Blueprintの登録
# ========================================

app.register_blueprint(auth_bp)
app.register_blueprint(textbook_bp)
app.register_blueprint(application_bp)
app.register_blueprint(request_bp)
app.register_blueprint(mypage_bp)


# ========================================
# トップページ
# ========================================

@app.route("/")
def index():
    return "教科書バトンへようこそ！"


# ========================================
# アプリケーション起動
# ========================================

if __name__ == "__main__":
    initialize_database()
    app.run(debug=True)
