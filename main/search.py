# main/search.py
import sqlite3
import os


BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "data", "student.db")


def search_student(name):
    """학생 이름을 기준으로 student 테이블에서 데이터를 검색한다."""
    try:
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row
        cur = conn.cursor()

        sql = """
            SELECT ID, Name, Mid, Final, Average, Grade
            FROM student
            WHERE Name LIKE ?
            ORDER BY ID ASC
        """

        cur.execute(sql, (f"%{name}%",))
        rows = cur.fetchall()
        conn.close()

        students = [dict(row) for row in rows]

        if not students:
            return {
                "success": True,
                "message": "검색 결과가 없습니다.",
                "data": []
            }

        return {
            "success": True,
            "message": f"{len(students)}명의 학생을 찾았습니다.",
            "data": students
        }

    except Exception as e:
        return {
            "success": False,
            "message": f"검색 중 오류가 발생했습니다: {str(e)}",
            "data": []
        }