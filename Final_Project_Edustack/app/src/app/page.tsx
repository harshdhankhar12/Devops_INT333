"use client";

import { useCallback, useEffect, useMemo, useState } from "react";

type Role = "Student" | "Instructor" | "Admin";

interface Course {
  id: number;
  code: string;
  title: string;
  instructor: string;
  category: string;
  description: string;
  enrolled_count: number;
  total_lessons: number;
  completed_lessons: number;
}

interface Lesson {
  id: number;
  course_id: number;
  title: string;
  completed: boolean;
}

interface Enrollment {
  id: number;
  course_id: number;
  student_name: string;
  student_email: string;
  enrolled_at: string;
}

interface HealthInfo {
  status: string;
  database: string;
  hostname: string;
  containerIp: string;
  baselineActive: boolean;
  deployedAt: string;
}

export default function HomePage() {
  const [role, setRole] = useState<Role>("Student");
  const [courses, setCourses] = useState<Course[]>([]);
  const [lessons, setLessons] = useState<Lesson[]>([]);
  const [enrollments, setEnrollments] = useState<Enrollment[]>([]);
  const [health, setHealth] = useState<HealthInfo | null>(null);
  const [search, setSearch] = useState("");
  const [category, setCategory] = useState("All");
  const [expandedCourseId, setExpandedCourseId] = useState<number | null>(null);
  const [showEnrollModal, setShowEnrollModal] = useState(false);
  const [showCourseModal, setShowCourseModal] = useState(false);

  const [enrollName, setEnrollName] = useState("");
  const [enrollEmail, setEnrollEmail] = useState("");
  const [enrollCourseId, setEnrollCourseId] = useState<number>(1);

  const [newCode, setNewCode] = useState("");
  const [newTitle, setNewTitle] = useState("");
  const [newInstructor, setNewInstructor] = useState("");
  const [newCategory, setNewCategory] = useState("DevOps");
  const [newDesc, setNewDesc] = useState("");

  const loadData = useCallback(async () => {
    try {
      const [healthRes, coursesRes] = await Promise.all([
        fetch("/api/health", { cache: "no-store" }),
        fetch("/api/courses", { cache: "no-store" }),
      ]);
      const healthData = await healthRes.json();
      setHealth(healthData);

      if (coursesRes.ok) {
        const data = await coursesRes.json();
        setCourses(data.courses || []);
        setLessons(data.lessons || []);
        setEnrollments(data.enrollments || []);
        if (data.courses?.length && !enrollCourseId) {
          setEnrollCourseId(data.courses[0].id);
        }
      }
    } catch {
      setHealth((prev) =>
        prev ? { ...prev, status: "degraded", database: "unavailable" } : null
      );
    }
  }, [enrollCourseId]);

  useEffect(() => {
    loadData();
  }, [loadData]);

  const categories = useMemo(() => {
    const set = new Set(courses.map((c) => c.category));
    return ["All", ...Array.from(set)];
  }, [courses]);

  const filteredCourses = useMemo(() => {
    return courses.filter((c) => {
      const matchesCategory = category === "All" || c.category === category;
      const q = search.trim().toLowerCase();
      const matchesSearch =
        !q ||
        c.title.toLowerCase().includes(q) ||
        c.code.toLowerCase().includes(q) ||
        c.instructor.toLowerCase().includes(q);
      return matchesCategory && matchesSearch;
    });
  }, [courses, category, search]);

  const totalEnrollments = courses.reduce((acc, c) => acc + c.enrolled_count, 0);
  const totalLessons = courses.reduce((acc, c) => acc + c.total_lessons, 0);
  const completedLessons = courses.reduce((acc, c) => acc + c.completed_lessons, 0);

  async function toggleLesson(lesson: Lesson) {
    await fetch(`/api/lessons/${lesson.id}`, {
      method: "PATCH",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ completed: !lesson.completed }),
    });
    await loadData();
  }

  async function handleEnroll(e: React.FormEvent) {
    e.preventDefault();
    const res = await fetch("/api/enrollments", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        name: enrollName,
        email: enrollEmail,
        courseId: enrollCourseId,
      }),
    });
    if (res.ok) {
      setEnrollName("");
      setEnrollEmail("");
      setShowEnrollModal(false);
      await loadData();
    }
  }

  async function handleCreateCourse(e: React.FormEvent) {
    e.preventDefault();
    const res = await fetch("/api/courses", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        code: newCode,
        title: newTitle,
        instructor: newInstructor,
        category: newCategory,
        description: newDesc,
      }),
    });
    if (res.ok) {
      setNewCode("");
      setNewTitle("");
      setNewInstructor("");
      setNewDesc("");
      setShowCourseModal(false);
      await loadData();
    }
  }

  const dbConnected = health?.database === "connected";

  return (
    <>
      <nav className="navbar">
        <div className="brand">
          <span className="brand-badge">EduStack</span>
          <span>Learning Management System</span>
        </div>

        <div className="nav-controls">
          <div className="role-group">
            {(["Student", "Instructor", "Admin"] as Role[]).map((r) => (
              <button
                key={r}
                type="button"
                className={`role-btn ${role === r ? "active" : ""}`}
                onClick={() => setRole(r)}
              >
                {r}
              </button>
            ))}
          </div>

          <span className={`status-pill ${dbConnected ? "ok" : "err"}`}>
            DB: {dbConnected ? "Connected" : "Unavailable"}
          </span>
        </div>
      </nav>

      <main className="container">
        {role === "Admin" && health && (
          <section className="telemetry-strip">
            <div className="telemetry-item">
              <span>Container Hostname</span>
              <strong>{health.hostname}</strong>
            </div>
            <div className="telemetry-item">
              <span>Dynamic Docker IP</span>
              <strong>{health.containerIp}</strong>
            </div>
            <div className="telemetry-item">
              <span>OS Baseline (/etc/motd)</span>
              <strong>{health.baselineActive ? "Enforced" : "Missing"}</strong>
            </div>
            <div className="telemetry-item">
              <span>Deployed At</span>
              <strong>{health.deployedAt}</strong>
            </div>
          </section>
        )}

        <section className="kpi-grid">
          <div className="kpi-card">
            <div className="kpi-label">Total Courses</div>
            <div className="kpi-value">{courses.length}</div>
          </div>
          <div className="kpi-card">
            <div className="kpi-label">Active Enrollments</div>
            <div className="kpi-value">{totalEnrollments}</div>
          </div>
          <div className="kpi-card">
            <div className="kpi-label">Modules Completed</div>
            <div className="kpi-value">
              {completedLessons} / {totalLessons}
            </div>
          </div>
          <div className="kpi-card">
            <div className="kpi-label">Active View Role</div>
            <div className="kpi-value">{role}</div>
          </div>
        </section>

        <section className="toolbar">
          <div className="search-group">
            <input
              className="input"
              placeholder="Search courses, codes, instructors..."
              value={search}
              onChange={(e) => setSearch(e.target.value)}
            />
            <select
              className="select"
              value={category}
              onChange={(e) => setCategory(e.target.value)}
            >
              {categories.map((cat) => (
                <option key={cat} value={cat}>
                  {cat}
                </option>
              ))}
            </select>
          </div>

          <div className="nav-controls">
            <button
              type="button"
              className="btn btn-secondary"
              onClick={() => setShowEnrollModal(true)}
            >
              + Enroll Student
            </button>
            {(role === "Instructor" || role === "Admin") && (
              <button
                type="button"
                className="btn btn-primary"
                onClick={() => setShowCourseModal(true)}
              >
                + Add Course
              </button>
            )}
          </div>
        </section>

        <section className="course-grid">
          {filteredCourses.map((course) => {
            const pct =
              course.total_lessons > 0
                ? Math.round((course.completed_lessons / course.total_lessons) * 100)
                : 0;
            const courseLessons = lessons.filter((l) => l.course_id === course.id);
            const courseEnrollments = enrollments.filter(
              (e) => e.course_id === course.id
            );
            const expanded = expandedCourseId === course.id;

            return (
              <article key={course.id} className="course-card">
                <div className="course-header">
                  <span className="course-code">{course.code}</span>
                  <span className="category-tag">{course.category}</span>
                </div>

                <div>
                  <h2 className="course-title">{course.title}</h2>
                  <p className="course-desc">{course.description}</p>
                </div>

                <div className="progress-track">
                  <div className="progress-fill" style={{ width: `${pct}%` }} />
                </div>

                <div className="course-meta">
                  <span>Instructor: {course.instructor}</span>
                  <span>
                    {course.enrolled_count} enrolled • {pct}% done
                  </span>
                </div>

                <button
                  type="button"
                  className="btn btn-secondary"
                  onClick={() =>
                    setExpandedCourseId(expanded ? null : course.id)
                  }
                >
                  {expanded ? "Hide Modules" : `View Modules (${courseLessons.length})`}
                </button>

                {expanded && (
                  <div className="lesson-list">
                    {courseLessons.map((lesson) => (
                      <label key={lesson.id} className="lesson-item">
                        <input
                          type="checkbox"
                          checked={lesson.completed}
                          onChange={() => toggleLesson(lesson)}
                        />
                        <span>{lesson.title}</span>
                      </label>
                    ))}

                    {(role === "Instructor" || role === "Admin") &&
                      courseEnrollments.length > 0 && (
                        <div className="course-meta" style={{ marginTop: "0.4rem" }}>
                          <span>
                            Students:{" "}
                            {courseEnrollments
                              .map((e) => e.student_name)
                              .join(", ")}
                          </span>
                        </div>
                      )}
                  </div>
                )}
              </article>
            );
          })}
        </section>
      </main>

      {showEnrollModal && (
        <div className="modal-backdrop">
          <form className="modal" onSubmit={handleEnroll}>
            <h3>Enroll Student</h3>
            <div className="form-field">
              <label>Student Name</label>
              <input
                required
                value={enrollName}
                onChange={(e) => setEnrollName(e.target.value)}
                placeholder="Harsh"
              />
            </div>
            <div className="form-field">
              <label>Email</label>
              <input
                type="email"
                required
                value={enrollEmail}
                onChange={(e) => setEnrollEmail(e.target.value)}
                placeholder="harsh@edustack.local"
              />
            </div>
            <div className="form-field">
              <label>Course</label>
              <select
                value={enrollCourseId}
                onChange={(e) => setEnrollCourseId(Number(e.target.value))}
              >
                {courses.map((c) => (
                  <option key={c.id} value={c.id}>
                    {c.code} — {c.title}
                  </option>
                ))}
              </select>
            </div>
            <div className="modal-actions">
              <button
                type="button"
                className="btn btn-secondary"
                onClick={() => setShowEnrollModal(false)}
              >
                Cancel
              </button>
              <button type="submit" className="btn btn-primary">
                Enroll
              </button>
            </div>
          </form>
        </div>
      )}

      {showCourseModal && (
        <div className="modal-backdrop">
          <form className="modal" onSubmit={handleCreateCourse}>
            <h3>Add New Course</h3>
            <div className="form-field">
              <label>Course Code</label>
              <input
                required
                value={newCode}
                onChange={(e) => setNewCode(e.target.value)}
                placeholder="INT401"
              />
            </div>
            <div className="form-field">
              <label>Title</label>
              <input
                required
                value={newTitle}
                onChange={(e) => setNewTitle(e.target.value)}
                placeholder="Kubernetes & GitOps"
              />
            </div>
            <div className="form-field">
              <label>Instructor</label>
              <input
                required
                value={newInstructor}
                onChange={(e) => setNewInstructor(e.target.value)}
                placeholder="Manpreet Kaur"
              />
            </div>
            <div className="form-field">
              <label>Category</label>
              <input
                required
                value={newCategory}
                onChange={(e) => setNewCategory(e.target.value)}
              />
            </div>
            <div className="form-field">
              <label>Description</label>
              <textarea
                rows={2}
                value={newDesc}
                onChange={(e) => setNewDesc(e.target.value)}
              />
            </div>
            <div className="modal-actions">
              <button
                type="button"
                className="btn btn-secondary"
                onClick={() => setShowCourseModal(false)}
              >
                Cancel
              </button>
              <button type="submit" className="btn btn-primary">
                Create Course
              </button>
            </div>
          </form>
        </div>
      )}
    </>
  );
}
