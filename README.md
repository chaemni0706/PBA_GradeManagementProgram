# 성적 관리 프로그램

## 프로젝트 소개

본 프로젝트는 Python Flask 기반으로 구현한 웹 기반 성적 관리 시스템이다.  
사용자는 웹 페이지를 통해 학생 성적을 검색(Search)하거나 새로운 학생 데이터를 추가(Add)할 수 있다.

SQLite Database를 활용하여 학생 데이터를 저장 및 관리하며, Flask 서버를 통해 Frontend와 Database를 연결하였다.

또한 JavaScript의 fetch()를 활용한 AJAX 기반 비동기 처리를 적용하여 페이지 새로고침 없이 데이터를 처리할 수 있도록 구현하였다.

---

# 개발 목적

- Flask 기반 웹 애플리케이션 구조 학습
- SQLite Database 연동 학습
- REST API 구현 학습
- AJAX 기반 비동기 처리 학습
- Frontend / Backend / Database 구조 이해
- Dashboard 형태 UI 구현

---

# 사용 기술

## Backend
- Python
- Flask
- SQLite
- Pandas

## Frontend
- HTML
- CSS
- JavaScript
- Bootstrap

---

# 프로젝트 구조

```text
program/
│
├── data/
│   ├── student.xlsx
│   └── student.db
│
├── main/
│   ├── init_db.py
│   ├── check_db.py
│   ├── search.py
│   ├── add.py
│   └── app.py
│
├── templates/
│   └── index.html
│
├── static/
│   ├── css/
│   │   └── style.css
│   │
│   └── js/
│       └── main.js
│
├── requirements.txt
└── README.md