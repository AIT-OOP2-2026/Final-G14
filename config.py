
import os
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent


class Config:
    # Flaskのセッション・フォーム保護に使用
    SECRET_KEY = os.environ.get(
        "SECRET_KEY",
        "dev-secret-key-change-before-deployment"
    )

    # データベース
    DATABASE_PATH = BASE_DIR / "instance" / "textbook_baton.db"

    # 画像アップロード
    UPLOAD_FOLDER = BASE_DIR / "uploads"
    MAX_CONTENT_LENGTH = 5 * 1024 * 1024  # 5MB

    # アップロード可能な画像形式
    ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "webp"}
