
from datetime import datetime

from peewee import (
    Model,
    AutoField,
    CharField,
    IntegerField,
    BooleanField,
    TextField,
    DateTimeField,
    ForeignKeyField,
)

from flask_login import UserMixin

from db import db


# ========================================
# ステータス定数
# ========================================

# 教科書のステータス
TEXTBOOK_AVAILABLE = "available"
TEXTBOOK_PENDING = "pending"
TEXTBOOK_COMPLETED = "completed"

# リクエストのステータス
REQUEST_OPEN = "open"
REQUEST_RESOLVED = "resolved"

# 譲渡申請のステータス
APPLICATION_PENDING = "pending"
APPLICATION_CANCELLED = "cancelled"
APPLICATION_COMPLETED = "completed"


# ========================================
# 基本モデル
# ========================================

class BaseModel(Model):
    """すべてのモデルで共通して使用する設定"""

    class Meta:
        database = db


# ========================================
# User（ユーザー）
# ========================================

class User(UserMixin, BaseModel):
    user_id = AutoField()
    username = CharField(max_length=50)
    email = CharField(max_length=255, unique=True)
    password_hash = CharField(max_length=255)
    university = CharField(max_length=100)
    department = CharField(max_length=100)
    grade = IntegerField()
    created_at = DateTimeField(default=datetime.now)

    def get_id(self):
        return str(self.user_id)


# ========================================
# Textbook（教科書）
# ========================================

class Textbook(BaseModel):
    textbook_id = AutoField()
    user = ForeignKeyField(
        User,
        backref="textbooks",
        on_delete="CASCADE"
    )

    title = CharField(max_length=255)
    author = CharField(max_length=255)
    subject_name = CharField(max_length=255)
    image_path = CharField(max_length=255, null=True)

    usage_period = CharField(max_length=100)
    usage_frequency = CharField(max_length=100)

    condition = CharField(max_length=1)
    has_writing = BooleanField(default=False)

    description = TextField(null=True)
    available_days = CharField(max_length=255)
    available_time = CharField(max_length=255)
    handover_location = CharField(max_length=255)

    status = CharField(
        max_length=20,
        default=TEXTBOOK_AVAILABLE
    )

    created_at = DateTimeField(default=datetime.now)


# ========================================
# Request（リクエスト）
# ========================================

class Request(BaseModel):
    request_id = AutoField()
    user = ForeignKeyField(
        User,
        backref="requests",
        on_delete="CASCADE"
    )

    title = CharField(max_length=255)
    subject_name = CharField(max_length=255)
    author = CharField(max_length=255, null=True)
    publisher = CharField(max_length=255, null=True)
    desired_condition = CharField(max_length=1, null=True)

    description = TextField(null=True)

    status = CharField(
        max_length=20,
        default=REQUEST_OPEN
    )

    created_at = DateTimeField(default=datetime.now)


# ========================================
# Comment（コメント）
# ========================================

class Comment(BaseModel):
    comment_id = AutoField()

    request = ForeignKeyField(
        Request,
        backref="comments",
        on_delete="CASCADE"
    )

    user = ForeignKeyField(
        User,
        backref="comments",
        on_delete="CASCADE"
    )

    content = TextField()
    created_at = DateTimeField(default=datetime.now)


# ========================================
# Application（譲渡申請）
# ========================================

class Application(BaseModel):
    application_id = AutoField()

    textbook = ForeignKeyField(
        Textbook,
        backref="applications",
        on_delete="CASCADE"
    )

    applicant = ForeignKeyField(
        User,
        backref="applications",
        on_delete="CASCADE"
    )

    status = CharField(
        max_length=20,
        default=APPLICATION_PENDING
    )

    created_at = DateTimeField(default=datetime.now)
    completed_at = DateTimeField(null=True)
