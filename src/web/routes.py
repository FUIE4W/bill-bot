from flask import Blueprint
from tasks.jobs import example_task

bp = Blueprint("web", __name__)

@bp.route("/")
def index():
    return "Service is running"

@bp.route("/enqueue")
def enqueue():
    example_task()
    return "Task enqueued"
