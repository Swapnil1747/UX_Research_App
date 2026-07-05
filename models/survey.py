from datetime import datetime

from models import db


class Survey(db.Model):

    __tablename__ = "surveys"

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False
    )

    platform = db.Column(db.String(100))

    navigation = db.Column(db.Integer)

    search = db.Column(db.Integer)

    video_quality = db.Column(db.Integer)

    loading_speed = db.Column(db.Integer)

    mobile_experience = db.Column(db.Integer)

    progress_tracking = db.Column(db.Integer)

    assignment = db.Column(db.Integer)

    quiz = db.Column(db.Integer)

    accessibility = db.Column(db.Integer)

    overall_rating = db.Column(db.Integer)

    feedback = db.Column(db.Text)

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )