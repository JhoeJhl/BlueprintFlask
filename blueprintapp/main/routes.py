from flask import render_template,redirect,url_for
from flask_login import login_required
from blueprintapp.models import User

from blueprintapp.main import main_bp

@main_bp.route("/")
def index():
    return redirect(url_for("auth.login"))

@main_bp.route("/dashboard")
@login_required
def dashboard():
    return render_template('main/dashboard.html')