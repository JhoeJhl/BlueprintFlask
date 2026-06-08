from flask import Blueprint

main_bp = Blueprint("main", __name__)

from blueprintapp.main import routes






