from flask import Blueprint

api = Blueprint("main", __name__)

@api.route("/")
def home():
    return {"message": "OK"}


