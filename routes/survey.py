from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user

from models import db
from models.survey import Survey

survey = Blueprint("survey", __name__)


@survey.route("/survey", methods=["GET", "POST"])
@login_required
def survey_page():

    if request.method == "POST":

        new_survey = Survey(

            user_id=current_user.id,

            platform=request.form["platform"],

            navigation=int(request.form["navigation"]),

            search=int(request.form["search"]),

            video_quality=int(request.form["video_quality"]),

            loading_speed=int(request.form["loading_speed"]),

            mobile_experience=int(request.form["mobile_experience"]),

            progress_tracking=int(request.form["progress_tracking"]),

            assignment=int(request.form["assignment"]),

            quiz=int(request.form["quiz"]),

            accessibility=int(request.form["accessibility"]),

            overall_rating=int(request.form["overall_rating"]),

            feedback=request.form["feedback"]

        )

        db.session.add(new_survey)

        db.session.commit()

        flash("Survey Submitted Successfully!", "success")

        return redirect(url_for("dashboard"))

    return render_template("survey.html")