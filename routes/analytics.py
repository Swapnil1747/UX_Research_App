# # from flask import Blueprint, render_template
# # from flask_login import login_required
# # from sqlalchemy import func

# # from flask import request, send_file
# # import pandas as pd
# # from io import BytesIO

# # from models.user import User
# # from models.survey import Survey
# # from models import db

# # analytics = Blueprint("analytics", __name__)


# # @analytics.route("/analytics")
# # @login_required
# # def analytics_dashboard():

# #     total_users = User.query.count()

# #     total_surveys = Survey.query.count()

# #     avg_rating = db.session.query(
# #         func.avg(Survey.overall_rating)
# #     ).scalar()

# #     platform_stats = db.session.query(
# #         Survey.platform,
# #         func.avg(Survey.overall_rating)
# #     ).group_by(Survey.platform).all()

# #     return render_template(
# #         "analytics.html",
# #         total_users=total_users,
# #         total_surveys=total_surveys,
# #         avg_rating=round(avg_rating or 0, 2),
# #         platform_stats=platform_stats
# #     )
    
# from flask import Blueprint, render_template, request, send_file
# from flask_login import login_required
# from models.survey import Survey
# import pandas as pd
# from io import BytesIO

# analytics = Blueprint(
#     "analytics",
#     __name__
# )


# @analytics.route("/analytics")
# @login_required
# def analytics_dashboard():

#     platform = request.args.get("platform")

#     query = Survey.query

#     if platform and platform != "All":
#         query = query.filter_by(platform=platform)

#     surveys = query.all()

#     total_surveys = len(surveys)

#     avg_rating = (
#         sum(s.overall_rating for s in surveys) / total_surveys
#         if total_surveys else 0
#     )

#     platform_data = {}

#     rating_data = {}

#     for survey in surveys:

#         platform_data[survey.platform] = (
#             platform_data.get(survey.platform,0)+1
#         )

#         rating_data[str(survey.overall_rating)] = (
#             rating_data.get(str(survey.overall_rating),0)+1
#         )

#     return render_template(
#         "analytics.html",
#         surveys=surveys,
#         total_surveys=total_surveys,
#         avg_rating=round(avg_rating,2),
#         platform_data=platform_data,
#         rating_data=rating_data
#     )


# @analytics.route("/export")
# @login_required
# def export_csv():

#     surveys = Survey.query.all()

#     rows=[]

#     for s in surveys:

#         rows.append({
#             "Platform":s.platform,
#             "Rating":s.overall_rating,
#             "Feedback":s.feedback
#         })

#     df=pd.DataFrame(rows)

#     output=BytesIO()

#     df.to_csv(output,index=False)

#     output.seek(0)

#     return send_file(
#         output,
#         download_name="Survey_Report.csv",
#         as_attachment=True,
#         mimetype="text/csv"
#     )


from flask import Blueprint, render_template, request, send_file
from flask_login import login_required
from models.survey import Survey
import pandas as pd
from io import StringIO, BytesIO

analytics = Blueprint(
    "analytics",
    __name__
)


@analytics.route("/analytics")
@login_required
def analytics_dashboard():

    platform = request.args.get("platform", "All")

    query = Survey.query

    if platform != "All":
        query = query.filter_by(platform=platform)

    surveys = query.all()

    total_surveys = len(surveys)

    if total_surveys > 0:
        avg_rating = round(
            sum((s.overall_rating or 0) for s in surveys) / total_surveys,
            2
        )
    else:
        avg_rating = 0

    platform_data = {}
    rating_data = {}

    for survey in surveys:

        # Platform count
        platform_data[survey.platform] = (
            platform_data.get(survey.platform, 0) + 1
        )

        # Rating count
        rating = str(survey.overall_rating or 0)
        rating_data[rating] = (
            rating_data.get(rating, 0) + 1
        )

    # Sort dictionaries (optional)
    platform_data = dict(sorted(platform_data.items()))
    rating_data = dict(sorted(rating_data.items()))

    return render_template(
        "analytics.html",
        surveys=surveys,
        total_surveys=total_surveys,
        avg_rating=avg_rating,
        platform_data=platform_data,
        rating_data=rating_data,
        selected_platform=platform
    )


@analytics.route("/export")
@login_required
def export_csv():

    surveys = Survey.query.all()

    rows = []

    for survey in surveys:
        rows.append({
            "Platform": survey.platform,
            "Overall Rating": survey.overall_rating,
            "Feedback": survey.feedback
        })

    df = pd.DataFrame(rows)

    csv_buffer = StringIO()
    df.to_csv(csv_buffer, index=False)

    output = BytesIO()
    output.write(csv_buffer.getvalue().encode("utf-8"))
    output.seek(0)

    return send_file(
        output,
        download_name="Survey_Report.csv",
        as_attachment=True,
        mimetype="text/csv"
    )