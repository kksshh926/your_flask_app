import pymysql
import pymysql.cursors
from flask import current_app


def get_db_connection():
    try:
        conn = pymysql.connect(
            host=current_app.config["DB_HOST"],
            user=current_app.config["DB_USER"],
            password=current_app.config["DB_PASSWORD"],
            db=current_app.config["DB_NAME"],
            charset=current_app.config["DB_CHARSET"],
            cursorclass=pymysql.cursors.DictCursor,
        )
        return conn
    except pymysql.Error as e:
        current_app.logger.error(f"DB Connection Error: {e}", exc_info=True)
        raise