import os
from flask import Flask
from dotenv import load_dotenv
from .config import Config


def create_app():
    load_dotenv()

    app = Flask(__name__, template_folder="../templates", static_folder="../static")
    app.config.from_object(Config)

    os.makedirs(os.path.join(app.root_path, "../static/uploads"), exist_ok=True)
    os.makedirs(os.path.join(app.root_path, "../static/pdfs"), exist_ok=True)

    app.json.ensure_ascii = False

    from .routes.main import bp as main_bp
    from .routes.auth import bp as auth_bp
    from .routes.board import bp as board_bp
    from .routes.board_api import bp as board_api_bp
    from .routes.diary import bp as diary_bp
    from .routes.todos import bp as todos_bp
    from .routes.study import bp as study_bp
    from .routes.admin import bp as admin_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(board_bp)
    app.register_blueprint(board_api_bp)
    app.register_blueprint(diary_bp)
    app.register_blueprint(todos_bp)
    app.register_blueprint(study_bp)
    app.register_blueprint(admin_bp)

    return app