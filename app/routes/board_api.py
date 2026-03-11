from flask import Blueprint, request, jsonify, session
from app.db import get_db_connection

bp = Blueprint("board_api", __name__, url_prefix="/api/posts")


@bp.route("", methods=["GET"])
def get_posts():
    conn = None
    try:
        conn = get_db_connection()
        with conn.cursor() as cursor:
            sql = """
                SELECT b.id, b.title, b.content, b.created_at, b.updated_at, u.username
                FROM board b
                JOIN users u ON b.user_id = u.id
                ORDER BY b.created_at DESC
            """
            cursor.execute(sql)
            posts = cursor.fetchall()

        return jsonify(posts), 200

    except Exception as e:
        print(f"데이터베이스 오류 (게시글 목록 API): {e}")
        return jsonify({"error": "Failed to fetch posts"}), 500

    finally:
        if conn:
            conn.close()


@bp.route("/<int:post_id>", methods=["GET"])
def get_post(post_id):
    conn = None
    try:
        conn = get_db_connection()
        with conn.cursor() as cursor:
            sql = """
                SELECT b.id, b.title, b.content, b.created_at, b.updated_at, b.user_id, u.username
                FROM board b
                JOIN users u ON b.user_id = u.id
                WHERE b.id = %s
            """
            cursor.execute(sql, (post_id,))
            post = cursor.fetchone()

        if not post:
            return jsonify({"error": "Post not found"}), 404

        return jsonify(post), 200

    except Exception as e:
        print(f"데이터베이스 오류 (게시글 상세 API): {e}")
        return jsonify({"error": "Failed to fetch post"}), 500

    finally:
        if conn:
            conn.close()


@bp.route("", methods=["POST"])
def create_post():
    if "loggedin" not in session:
        return jsonify({"error": "Unauthorized"}), 401

    data = request.get_json(silent=True)
    if not data:
        return jsonify({"error": "Invalid JSON body"}), 400

    title = data.get("title", "").strip()
    content = data.get("content", "").strip()
    user_id = session["id"]

    if not title or not content:
        return jsonify({"error": "Title and content are required"}), 400

    conn = None
    try:
        conn = get_db_connection()
        with conn.cursor() as cursor:
            sql = "INSERT INTO board (user_id, title, content) VALUES (%s, %s, %s)"
            cursor.execute(sql, (user_id, title, content))
            post_id = cursor.lastrowid

        conn.commit()

        return jsonify({
            "message": "Post created successfully",
            "post_id": post_id
        }), 201

    except Exception as e:
        print(f"데이터베이스 오류 (게시글 작성 API): {e}")
        return jsonify({"error": "Failed to create post"}), 500

    finally:
        if conn:
            conn.close()


@bp.route("/<int:post_id>", methods=["PUT"])
def update_post(post_id):
    if "loggedin" not in session:
        return jsonify({"error": "Unauthorized"}), 401

    data = request.get_json(silent=True)
    if not data:
        return jsonify({"error": "Invalid JSON body"}), 400

    title = data.get("title", "").strip()
    content = data.get("content", "").strip()

    if not title or not content:
        return jsonify({"error": "Title and content are required"}), 400

    conn = None
    try:
        conn = get_db_connection()
        with conn.cursor() as cursor:
            sql_check = "SELECT user_id FROM board WHERE id = %s"
            cursor.execute(sql_check, (post_id,))
            post = cursor.fetchone()

            if not post:
                return jsonify({"error": "Post not found"}), 404

            if post["user_id"] != session["id"]:
                return jsonify({"error": "Forbidden"}), 403

            sql_update = """
                UPDATE board
                SET title = %s, content = %s
                WHERE id = %s
            """
            cursor.execute(sql_update, (title, content, post_id))

        conn.commit()

        return jsonify({"message": "Post updated successfully"}), 200

    except Exception as e:
        print(f"데이터베이스 오류 (게시글 수정 API): {e}")
        return jsonify({"error": "Failed to update post"}), 500

    finally:
        if conn:
            conn.close()


@bp.route("/<int:post_id>", methods=["DELETE"])
def delete_post(post_id):
    if "loggedin" not in session:
        return jsonify({"error": "Unauthorized"}), 401

    conn = None
    try:
        conn = get_db_connection()
        with conn.cursor() as cursor:
            sql_check = "SELECT user_id FROM board WHERE id = %s"
            cursor.execute(sql_check, (post_id,))
            post = cursor.fetchone()

            if not post:
                return jsonify({"error": "Post not found"}), 404

            if post["user_id"] != session["id"]:
                return jsonify({"error": "Forbidden"}), 403

            sql_delete = "DELETE FROM board WHERE id = %s"
            cursor.execute(sql_delete, (post_id,))

        conn.commit()

        return jsonify({"message": "Post deleted successfully"}), 200

    except Exception as e:
        print(f"데이터베이스 오류 (게시글 삭제 API): {e}")
        return jsonify({"error": "Failed to delete post"}), 500

    finally:
        if conn:
            conn.close()