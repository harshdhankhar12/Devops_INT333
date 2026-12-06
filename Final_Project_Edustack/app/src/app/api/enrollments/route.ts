import { NextResponse } from "next/server";
import { pool } from "@/lib/db";

export const dynamic = "force-dynamic";

export async function POST(request: Request) {
  try {
    const body = await request.json();
    const { name, email, courseId } = body;

    if (!name || !email || !courseId) {
      return NextResponse.json({ error: "Missing required fields" }, { status: 400 });
    }

    const studentResult = await pool.query(
      `INSERT INTO students (name, email)
       VALUES ($1, $2)
       ON CONFLICT (email) DO UPDATE SET name = EXCLUDED.name
       RETURNING id`,
      [name, email]
    );

    const studentId = studentResult.rows[0].id;

    await pool.query(
      `INSERT INTO enrollments (student_id, course_id)
       VALUES ($1, $2)
       ON CONFLICT (student_id, course_id) DO NOTHING`,
      [studentId, Number(courseId)]
    );

    return NextResponse.json({ success: true }, { status: 201 });
  } catch (error) {
    return NextResponse.json(
      { error: error instanceof Error ? error.message : "Failed to enroll student" },
      { status: 500 }
    );
  }
}
