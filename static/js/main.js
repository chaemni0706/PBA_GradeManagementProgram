// static/js/main.js

document.addEventListener("DOMContentLoaded", function () {
    showToday();

    document.getElementById("searchBtn").addEventListener("click", searchStudent);
    document.getElementById("addForm").addEventListener("submit", addStudent);
});


function showToday() {
    const todayBox = document.getElementById("today");
    const today = new Date();

    todayBox.textContent = today.toLocaleDateString("ko-KR", {
        year: "numeric",
        month: "long",
        day: "numeric",
        weekday: "short"
    });
}


async function searchStudent() {
    const name = document.getElementById("searchName").value.trim();
    const messageBox = document.getElementById("searchMessage");
    const tableBody = document.getElementById("resultTable");

    if (!name) {
        messageBox.textContent = "검색할 학생 이름을 입력해주세요.";
        messageBox.className = "message-area message-error";
        return;
    }

    try {
        const response = await fetch(`/search?name=${encodeURIComponent(name)}`);
        const result = await response.json();

        messageBox.textContent = result.message;
        messageBox.className = result.success
            ? "message-area message-success"
            : "message-area message-error";

        tableBody.innerHTML = "";

        if (!result.data || result.data.length === 0) {
            tableBody.innerHTML = `
                <tr>
                    <td colspan="6" class="text-center text-muted">검색 결과가 없습니다.</td>
                </tr>
            `;
            return;
        }

        result.data.forEach(student => {
            const row = `
                <tr>
                    <td>${student.ID}</td>
                    <td>${student.Name}</td>
                    <td>${student.Mid}</td>
                    <td>${student.Final}</td>
                    <td>${student.Average}</td>
                    <td><span class="badge-grade">${student.Grade}</span></td>
                </tr>
            `;
            tableBody.insertAdjacentHTML("beforeend", row);
        });

    } catch (error) {
        messageBox.textContent = "검색 요청 중 문제가 발생했습니다.";
        messageBox.className = "message-area message-error";
    }
}


async function addStudent(event) {
    event.preventDefault();

    const messageBox = document.getElementById("addMessage");

    const data = {
        id: document.getElementById("studentId").value.trim(),
        name: document.getElementById("studentName").value.trim(),
        mid: document.getElementById("midScore").value,
        final: document.getElementById("finalScore").value
    };

    try {
        const response = await fetch("/add", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(data)
        });

        const result = await response.json();

        messageBox.textContent = result.message;
        messageBox.className = result.success
            ? "message-area message-success"
            : "message-area message-error";

        if (result.success) {
            document.getElementById("addForm").reset();

            if (result.stats) {
                document.getElementById("totalStudents").textContent = result.stats.total;
                document.getElementById("avgScore").textContent = result.stats.avg_score;
                document.getElementById("aCount").textContent = result.stats.a_count;
            }
        }

    } catch (error) {
        messageBox.textContent = "학생 추가 요청 중 문제가 발생했습니다.";
        messageBox.className = "message-area message-error";
    }
}