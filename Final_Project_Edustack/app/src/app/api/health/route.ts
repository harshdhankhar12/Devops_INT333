import { NextResponse } from "next/server";
import os from "os";
import fs from "fs";
import { pool } from "@/lib/db";

export const dynamic = "force-dynamic";

export async function GET() {
  const hostname = os.hostname();
  const interfaces = os.networkInterfaces();
  let containerIp = "127.0.0.1";

  for (const name of Object.keys(interfaces)) {
    for (const iface of interfaces[name] || []) {
      if (iface.family === "IPv4" && !iface.internal) {
        containerIp = iface.address;
        break;
      }
    }
  }

  let baselineActive = false;
  try {
    const motd = fs.readFileSync("/etc/motd", "utf8");
    baselineActive = motd.includes("EDUSTACK");
  } catch {
    baselineActive = false;
  }

  try {
    await pool.query("SELECT 1");
    return NextResponse.json({
      status: "ok",
      database: "connected",
      hostname,
      containerIp,
      baselineActive,
      deployedAt: process.env.DEPLOYED_AT || new Date().toISOString(),
    });
  } catch (error) {
    return NextResponse.json(
      {
        status: "degraded",
        database: "unavailable",
        hostname,
        containerIp,
        baselineActive,
        deployedAt: process.env.DEPLOYED_AT || new Date().toISOString(),
        error: error instanceof Error ? error.message : "Database error",
      },
      { status: 503 }
    );
  }
}
