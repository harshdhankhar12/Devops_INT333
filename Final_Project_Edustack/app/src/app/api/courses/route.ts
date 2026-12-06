import { NextResponse } from "next/server";
import { pool } from "@/lib/db";

export const dynamic = "force-dynamic";

export async function GET() {
  try {
    const coursesResult = await pool.query(`
      SELECT
        c.id,
        c.code,
        c.title,
        c.instructor,
        c.category,
        c.description,
        COUNT(DISTINCT e.id)::int AS enrolled_count,
        COUNT(DISTINCT l.id)::int AS total_lessons,
        COUNT(DISTINCT CASE WHEN l.completed THEN l.id END)::int AS completed_lessons
      FROM courses c
      LEFT JOIN enrollments e ON e.course_id = c.id
      LEFT JOIN lessons l ON l.course_id = c.id
      GROUP BY c.id
      ORDER BY c.id ASC
    `);

    const lessonsResult = await pool.query(`
      SELECT id, course_id, title, completed
      FROM lessons
      ORDER BY id ASC
    `);

    const enrollmentsResult = await pool.query(`
      SELECT e.id, e.course_id, s.name AS student_name, s.email AS student_email, e.enrolled_at
      FROM enrollments e
      JOIN students s ON s.id = e.student_id
      ORDER BY e.id DESC
    `);

    return NextResponse.json({
      courses: coursesResult.rows,
      lessons: lessonsResult.rows,
      enrollments: enrollmentsResult.rows,
    });
  } catch (error) {
    return NextResponse.json(
      { error: error instanceof Error ? error.message : "Failed to fetch courses" },
      { status: 500 }
    );
  }
}

export async function POST(request: Request) {
  try {
    const body = await request.json();
    const { code, title, instructor, category, description } = body;

    if (!code || !title || !instructor || !category) {
      return NextResponse.json({ error: "Missing required fields" }, { status: 400 });
    }

    const result = await pool.query(
      `INSERT INTO courses (code, title, instructor, category, description)
       VALUES ($1, $2, $3, $4, $5)
       RETURNING *`,
      [code, title, instructor, category, description || ""]
    );

    const course = result.rows[0];
    await pool.query(
      `INSERT INTO lessons (course_id, title, completed)
       VALUES ($1, $2, false), ($1, $3, false)`,
      [course.id, "Module 1: Introduction & Setup", "Module 2: Hands-on Lab"]
    );

    return NextResponse.json({ course }, { status: 201 });
  } catch (error) {
    return NextResponse.json(
      { error: error instanceof Error ? error.message : "Failed to create course" },
      { status: 500 }
    );
  }
}
