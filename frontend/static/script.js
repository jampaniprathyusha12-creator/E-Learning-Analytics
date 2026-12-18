
const API = "";

let allCourses = [];
let quizMap = {};
let quizChartInstance = null;

const courseImages = [
    "https://images.unsplash.com/photo-1516321318423-f06f85e504b3?w=500",
    "https://images.unsplash.com/photo-1519389950473-47ba0277781c?w=500",
    "https://images.unsplash.com/photo-1522202176988-66273c2fd55f?w=500",
    "https://images.unsplash.com/photo-1516321497487-e288fb19713f?w=500",
    "https://images.unsplash.com/photo-1509062522246-3755977927d7?w=500"
];

async function getData(endpoint) {
    const response = await fetch(`${API}${endpoint}`);

    if (!response.ok) {
        throw new Error(`Could not load ${endpoint}`);
    }

    return response.json();
}

function escapeHTML(value) {
    return String(value ?? "").replace(/[&<>"']/g, char => ({
        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        '"': "&quot;",
        "'": "&#039;"
    })[char]);
}

async function loadSummary() {
    try {
        const data = await getData("/api/summary");

        document.getElementById("totalUsers").textContent =
            Number(data.total_users || 0).toLocaleString();

        const score = Number(data.average_quiz_score || 0);
        document.getElementById("averageScore").textContent =
            `${score.toFixed(1)}%`;

        const completion = data.total_users
            ? (Number(data.completed_courses || 0) / Number(data.total_users)) * 100
            : 0;

        const percentage = Math.min(100, Math.max(0, completion));

        document.getElementById("completionPercent").textContent =
            `${percentage.toFixed(0)}%`;

        document.getElementById("completionValue").textContent =
            `${percentage.toFixed(0)}%`;

    } catch (error) {
        console.error("Summary error:", error);
        document.getElementById("totalUsers").textContent = "N/A";
        document.getElementById("averageScore").textContent = "N/A";
    }
}

async function loadCourses() {
    try {
        const [courses, scores] = await Promise.all([
            getData("/api/courses"),
            getData("/api/quiz-performance")
        ]);

        allCourses = courses;

        quizMap = {};
        scores.forEach(item => {
            quizMap[item.CourseName] = Number(item.average_score || 0);
        });

        displayCourses(allCourses);
    } catch (error) {
        console.error("Course error:", error);
        document.getElementById("courseGrid").innerHTML =
            '<p class="loading">Unable to load courses. Please check the server.</p>';
    }
}

function displayCourses(courses) {
    const grid = document.getElementById("courseGrid");

    if (!courses.length) {
        grid.innerHTML = '<p class="loading">No courses found.</p>';
        return;
    }

    grid.innerHTML = courses.slice(0, 6).map((course, index) => {
        const name = course.CourseName || "Learning Course";
        const enrollment = Number(course.enrollment || 0);
        const score = Number(quizMap[name] || 0);
        const progress = Math.max(0, Math.min(100, score));
        const image = courseImages[index % courseImages.length];

        return `
            <article class="course-card">
                <img class="course-image"
                     src="${image}"
                     alt="${escapeHTML(name)}"
                     loading="lazy">

                <div class="course-card-content">
                    <h4 title="${escapeHTML(name)}">${escapeHTML(name)}</h4>

                    <div class="course-meta">
                        <span>${enrollment.toLocaleString()} learners</span>
                        <span>${score.toFixed(0)}%</span>
                    </div>

                    <div class="course-progress">
                        <div style="width:${progress}%"></div>
                    </div>

                    <button type="button"
                            onclick="showCourseDetails(${index})">
                        View Course
                    </button>
                </div>
            </article>
        `;
    }).join("");
}

function showCourseDetails(index) {
    const course = allCourses[index];

    if (!course) return;

    const score = Number(quizMap[course.CourseName] || 0);

    alert(
        `Course: ${course.CourseName}\n` +
        `Learners: ${course.enrollment}\n` +
        `Average Quiz Score: ${score.toFixed(1)}%`
    );
}

async function loadQuizChart() {
    try {
        const scores = await getData("/api/quiz-performance");

        const topScores = scores.slice(0, 5);

        const labels = topScores.map(item => item.CourseName);
        const values = topScores.map(item =>
            Number(item.average_score || 0)
        );

        const canvas = document.getElementById("quizChart");

        if (quizChartInstance) {
            quizChartInstance.destroy();
        }

        quizChartInstance = new Chart(canvas, {
            type: "bar",
            data: {
                labels,
                datasets: [{
                    label: "Average Quiz Score",
                    data: values,
                    backgroundColor: [
                        "#8170e9",
                        "#a99cf4",
                        "#c9c1fa",
                        "#8170e9",
                        "#c9c1fa"
                    ],
                    borderRadius: 6,
                    borderSkipped: false,
                    barPercentage: 0.65
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: { display: false }
                },
                scales: {
                    x: {
                        grid: { display: false },
                        ticks: {
                            display: false
                        },
                        border: { display: false }
                    },
                    y: {
                        beginAtZero: true,
                        max: 100,
                        ticks: {
                            stepSize: 20,
                            font: { size: 8 },
                            color: "#88889a"
                        },
                        grid: {
                            color: "#e9e8f0",
                            borderDash: [3, 3]
                        },
                        border: { display: false }
                    }
                }
            }
        });
    } catch (error) {
        console.error("Chart error:", error);
    }
}

function setupSearch() {
    const search = document.getElementById("courseSearch");

    search.addEventListener("input", () => {
        const keyword = search.value.toLowerCase().trim();

        const filtered = allCourses.filter(course =>
            String(course.CourseName).toLowerCase().includes(keyword)
        );

        displayCourses(filtered);
    });
}

function setupTasks() {
    const addButton = document.getElementById("addTask");

    addButton.addEventListener("click", () => {
        const task = prompt("Enter your new learning task:");

        if (!task || !task.trim()) return;

        const todoCard = document.querySelector(".todo-card");
        const newTask = document.createElement("div");

        newTask.className = "todo-added";
        newTask.style.cssText =
            "margin-top:8px;font-size:10px;color:#555;";

        newTask.textContent = `✓ ${task.trim()}`;

        todoCard.appendChild(newTask);
    });
}

function setupSidebar() {
    document.querySelectorAll(".side-nav a").forEach(link => {
        link.addEventListener("click", () => {
            document.querySelectorAll(".side-nav a")
                .forEach(item => item.classList.remove("active"));

            link.classList.add("active");
        });
    });
}

document.addEventListener("DOMContentLoaded", async () => {
    setupSearch();
    setupTasks();
    setupSidebar();

    await Promise.all([
        loadSummary(),
        loadCourses(),
        loadQuizChart()
    ]);
});
