from flask import Blueprint, render_template
from flask_login import login_required
from sqlalchemy import func

from models.user import User
from models.survey import Survey
from models import db

admin = Blueprint(
    "admin",
    __name__,
    url_prefix="/admin"
)


@admin.route("/dashboard")
@login_required
def dashboard():

    total_users = User.query.count()

    total_surveys = Survey.query.count()

    avg_rating = db.session.query(
        func.avg(Survey.overall_rating)
    ).scalar() or 0

    latest_surveys = Survey.query.order_by(
        Survey.id.desc()
    ).limit(10).all()

    return render_template(
        "admin/dashboard.html",
        total_users=total_users,
        total_surveys=total_surveys,
        avg_rating=round(avg_rating,2),
        latest_surveys=latest_surveys
    )
    
@admin.route("/users")
@login_required
def users():

    users = User.query.all()

    return render_template(
        "admin/users.html",
        users=users
    )
@admin.route("/surveys")
@login_required
def surveys():

    surveys = Survey.query.all()

    return render_template(
        "admin/surveys.html",
        surveys=surveys
    )