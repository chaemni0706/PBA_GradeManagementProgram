# main/app.py
from flask import Flask, render_template, request, jsonify
import sqlite3
import os

from search import search_student
from add import add_student


BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "data", "student.db")

app = Flask(
    __name__,
    template_folder=os.path.join(BASE_DIR, "templates"),
    static_folder=os.path.join(BASE_DIR, "static")
)


def get_stats():
    """DB에서 통계 카드에 표시할 데이터를 조회한다."""
    try:
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row
        cur = conn.cursor()

        cur.execute("SELECT COUNT(*) AS total FROM student")
        total = cur.fetchone()["total"]

        cur.execute("SELECT AVG(Average) AS avg_score FROM student")
        avg_score = cur.fetchone()["avg_score"] or 0

        cur.execute("SELECT COUNT(*) AS a_count FROM student WHERE Grade = 'A'")
        a_count = cur.fetchone()["a_count"]

        conn.close()

        return {
            "total": total,
            "avg_score": round(avg_score, 2),
            "a_count": a_count
        }

    except Exception:
        return {
            "total": 0,
            "avg_score": 0,
            "a_count": 0
        }


@app.route("/")
def index():
    """메인 페이지를 렌더링한다."""
    stats = get_stats()
    return render_template("index.html", stats=stats)


@app.route("/search", methods=["GET"])
def search():
    """학생 이름으로 검색한다."""
    name = request.args.get("name", "").strip()

    if not name:
        return jsonify({
            "success": False,
            "message": "검색할 학생 이름을 입력해주세요.",
            "data": []
        })

    result = search_student(name)

    return jsonify(result)


@app.route("/add", methods=["POST"])
def add():
    """학생 정보를 추가한다."""
    data = request.get_json()
    result = add_student(data)

    if result.get("success"):
        result["stats"] = get_stats()

    return jsonify(result)


@app.route("/stats", methods=["GET"])
def stats():
    """통계 정보를 JSON으로 반환한다."""
    return jsonify({
        "success": True,
        "stats": get_stats()
    })


if __name__ == "__main__":
    app.run(debug=True)