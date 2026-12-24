
from pathlib import Path

from peewee import SqliteDatabase


# ========================================
# データベースの保存先
# ========================================

BASE_DIR = Path(__file__).resolve().parent

INSTANCE_DIR = BASE_DIR / "instance"
INSTANCE_DIR.mkdir(exist_ok=True)

DATABASE_PATH = INSTANCE_DIR / "textbook_baton.db"


# ========================================
# SQLiteデータベース接続
# ========================================

db = SqliteDatabase(
    str(DATABASE_PATH),
    pragmas={
        "foreign_keys": 1
    }
)


# ========================================
# データベース初期化
# ========================================

def initialize_database():
    """データベースとテーブルを初期化する"""

    from models import (
        User,
        Textbook,
        Request,
        Comment,
        Application,
    )

    db.connect(reuse_if_open=True)

    db.create_tables(
        [
            User,
            Textbook,
            Request,
            Comment,
            Application,
        ],
        safe=True
    )
