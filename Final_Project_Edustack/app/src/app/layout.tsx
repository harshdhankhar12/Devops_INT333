import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "EduStack LMS — Automated Infrastructure Platform",
  description: "Multi-tier LMS provisioned with Terraform and Ansible on Docker",
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
