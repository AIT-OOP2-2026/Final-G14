from flask import Blueprint

request_bp = Blueprint("request", __name__, url_prefix="/requests")