from flask import Blueprint, render_template
from flask_login import login_required

from models.survey import Survey
from utils.ai import analyze_feedback

ai = Blueprint("ai", __name__)


@ai.route("/ai-report/<int:id>")
@login_required
def ai_report(id):

    survey = Survey.query.get_or_404(id)

    report = analyze_feedback(
        survey.feedback
    )

    return render_template(
        "ai_report.html",
        survey=survey,
        report=report
    )