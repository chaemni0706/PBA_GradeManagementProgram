# main/add.py
import sqlite3
import os


BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "data", "student.db")


def calculate_grade(average):
    """평균 점수를 기준으로 등급을 계산한다."""
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    return "F"


def add_student(data):
    """학생 정보를 검증한 뒤 DB에 추가한다."""
    try:
        if not data:
            return {
                "success": False,
                "message": "입력 데이터가 없습니다."
            }

        student_id = str(data.get("id", "")).strip()
        name = str(data.get("name", "")).strip()
        mid = data.get("mid")
        final = data.get("final")

        if not student_id or not name or mid is None or final is None:
            return {
                "success": False,
                "message": "ID, 이름, 중간고사, 기말고사를 모두 입력해주세요."
            }

        try:
            mid = float(mid)
            final = float(final)
        except ValueError:
            return {
                "success": False,
                "message": "중간고사와 기말고사는 숫자로 입력해주세요."
            }

        if mid < 0 or mid > 100 or final < 0 or final > 100:
            return {
                "success": False,
                "message": "점수는 0점 이상 100점 이하로 입력해주세요."
            }

        average = round((mid + final) / 2, 2)
        grade = calculate_grade(average)

        conn = sqlite3.connect(DB_PATH)
        cur = conn.cursor()

        cur.execute("SELECT COUNT(*) FROM student WHERE ID = ?", (student_id,))
        exists = cur.fetchone()[0]

        if exists > 0:
            conn.close()
            return {
                "success": False,
                "message": "이미 존재하는 ID입니다. 다른 ID를 입력해주세요."
            }

        sql = """
            INSERT INTO student (ID, Name, Mid, Final, Average, Grade)
            VALUES (?, ?, ?, ?, ?, ?)
        """

        cur.execute(sql, (student_id, name, mid, final, average, grade))
        conn.commit()
        conn.close()

        return {
            "success": True,
            "message": "학생 정보가 성공적으로 추가되었습니다.",
            "student": {
                "ID": student_id,
                "Name": name,
                "Mid": mid,
                "Final": final,
                "Average": average,
                "Grade": grade
            }
        }

    except Exception as e:
        return {
            "success": False,
            "message": f"학생 추가 중 오류가 발생했습니다: {str(e)}"
        }