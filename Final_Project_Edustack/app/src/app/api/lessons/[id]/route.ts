import { NextResponse } from "next/server";
import { pool } from "@/lib/db";

export const dynamic = "force-dynamic";

export async function PATCH(
  request: Request,
  context: { params: { id: string } }
) {
  try {
    const body = await request.json();
    const { completed } = body;
    const lessonId = Number(context.params.id);

    const result = await pool.query(
      `UPDATE lessons SET completed = $1 WHERE id = $2 RETURNING *`,
      [Boolean(completed), lessonId]
    );

    if (result.rowCount === 0) {
      return NextResponse.json({ error: "Lesson not found" }, { status: 404 });
    }

    return NextResponse.json({ lesson: result.rows[0] });
  } catch (error) {
    return NextResponse.json(
      { error: error instanceof Error ? error.message : "Failed to update lesson" },
      { status: 500 }
    );
  }
}
