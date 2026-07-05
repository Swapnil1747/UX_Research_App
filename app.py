from flask import Flask, render_template, redirect, url_for
from flask_login import LoginManager, login_required, current_user

from config import Config
from models import db

login_manager = LoginManager()


def create_app():

    app = Flask(__name__)
    app.config.from_object(Config)

    from routes.survey import survey
    app.register_blueprint(survey)

    from routes.analytics import analytics
    app.register_blueprint(analytics)
    
    from routes.ai import ai
    app.register_blueprint(ai)
    
    from routes.admin import admin

    app.register_blueprint(admin)
    db.init_app(app)

    login_manager.init_app(app)
    login_manager.login_view = "auth.login"

    # Import models
    from models.user import User
    from models.survey import Survey

    # Import blueprint
    from routes.auth import auth
    app.register_blueprint(auth)

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    @app.route("/")
    def home():
        return redirect(url_for("auth.login"))

    from models.survey import Survey

    @app.route("/dashboard")
    @login_required
    def dashboard():

        surveys = Survey.query.filter_by(
            user_id=current_user.id
        ).order_by(Survey.created_at.desc()).all()

        return render_template(
            "dashboard.html",
            user=current_user,
            surveys=surveys
        )
        @app.route("/logout")
        @login_required
        def logout():

            logout_user()

            flash("Logged out successfully!", "success")

            return redirect(url_for("login"))
    
    with app.app_context():
        db.create_all()

    return app


app = create_app()

if __name__ == "__main__":
    app.run(debug=True)