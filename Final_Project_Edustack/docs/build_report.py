import os
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DIAGRAMS_DIR = os.path.join(BASE_DIR, "diagrams")
SCREENSHOTS_DIR = os.path.join(BASE_DIR, "screenshots")
OUTPUT_PATH = os.path.join(BASE_DIR, "EduStack_INT333_Project_Report.docx")

NAVY = RGBColor(0x1B, 0x36, 0x5D)
SLATE = RGBColor(0x33, 0x41, 0x55)
MUTED = RGBColor(0x64, 0x74, 0x8B)


def set_cell_shading(cell, fill_hex):
    shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    cell._tc.get_or_add_tcPr().append(shading)


def set_cell_margins(cell, top=100, bottom=100, left=140, right=140):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement("w:tcMar")
    for m, val in [("top", top), ("bottom", bottom), ("left", left), ("right", right)]:
        node = OxmlElement(f"w:{m}")
        node.set(qn("w:w"), str(val))
        node.set(qn("w:type"), "dxa")
        tcMar.append(node)
    tcPr.append(tcMar)


def add_page_number_to_run(run):
    fldChar1 = parse_xml(r'<w:fldChar %s w:fldCharType="begin"/>' % nsdecls("w"))
    instrText = parse_xml(r'<w:instrText %s xml:space="preserve"> PAGE </w:instrText>' % nsdecls("w"))
    fldChar2 = parse_xml(r'<w:fldChar %s w:fldCharType="separate"/>' % nsdecls("w"))
    fldChar3 = parse_xml(r'<w:fldChar %s w:fldCharType="end"/>' % nsdecls("w"))
    run._r.append(fldChar1)
    run._r.append(instrText)
    run._r.append(fldChar2)
    run._r.append(fldChar3)


def setup_styles(doc):
    for section in doc.sections:
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)
        section.different_first_page_header_footer = True

        header = section.header
        hp = header.paragraphs[0]
        hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        hrun = hp.add_run("EduStack — Automated LMS Platform  |  INT333 Project Report")
        hrun.font.name = "Calibri"
        hrun.font.size = Pt(9)
        hrun.font.color.rgb = MUTED

        footer = section.footer
        fp = footer.paragraphs[0]
        fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        fr1 = fp.add_run("Lovely Professional University  |  Page ")
        fr1.font.name = "Calibri"
        fr1.font.size = Pt(9)
        fr1.font.color.rgb = MUTED
        fr2 = fp.add_run()
        fr2.font.name = "Calibri"
        fr2.font.size = Pt(9)
        fr2.font.color.rgb = MUTED
        add_page_number_to_run(fr2)

    normal = doc.styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(12)
    normal.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)
    normal.paragraph_format.line_spacing = 1.5
    normal.paragraph_format.space_after = Pt(6)


def add_h1(doc, text, page_break=True):
    if page_break:
        doc.add_page_break()
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(10)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text)
    r.bold = True
    r.font.name = "Calibri"
    r.font.size = Pt(18)
    r.font.color.rgb = NAVY
    return p


def add_h2(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text)
    r.bold = True
    r.font.name = "Calibri"
    r.font.size = Pt(14)
    r.font.color.rgb = NAVY
    return p


def add_h3(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text)
    r.bold = True
    r.font.name = "Calibri"
    r.font.size = Pt(12)
    r.font.color.rgb = SLATE
    return p


def add_p(doc, text, bold_prefix=None):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.space_after = Pt(6)
    if bold_prefix:
        rb = p.add_run(bold_prefix)
        rb.bold = True
    p.add_run(text)
    return p


def add_bullet(doc, text, bold_prefix=None):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.line_spacing = 1.4
    p.paragraph_format.space_after = Pt(4)
    if bold_prefix:
        rb = p.add_run(bold_prefix)
        rb.bold = True
    p.add_run(text)
    return p


def add_code_block(doc, code_text):
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = tbl.cell(0, 0)
    set_cell_shading(cell, "F1F5F9")
    set_cell_margins(cell, top=120, bottom=120, left=160, right=160)
    p = cell.paragraphs[0]
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_after = Pt(0)
    r = p.add_run(code_text.strip("\n"))
    r.font.name = "Consolas"
    r.font.size = Pt(9.5)
    r.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)
    sp = doc.add_paragraph()
    sp.paragraph_format.space_after = Pt(4)


def add_styled_table(doc, headers, rows):
    tbl = doc.add_table(rows=len(rows) + 1, cols=len(headers))
    tbl.style = "Table Grid"
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER

    for idx, h in enumerate(headers):
        cell = tbl.rows[0].cells[idx]
        set_cell_shading(cell, "1B365D")
        set_cell_margins(cell, top=90, bottom=90, left=110, right=110)
        p = cell.paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(h)
        r.bold = True
        r.font.size = Pt(10.5)
        r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

    for r_idx, row in enumerate(rows):
        bg = "F8FAFC" if r_idx % 2 == 1 else "FFFFFF"
        for c_idx, val in enumerate(row):
            cell = tbl.rows[r_idx + 1].cells[c_idx]
            set_cell_shading(cell, bg)
            set_cell_margins(cell, top=80, bottom=80, left=110, right=110)
            p = cell.paragraphs[0]
            p.paragraph_format.line_spacing = 1.25
            p.paragraph_format.space_after = Pt(0)
            r = p.add_run(str(val))
            r.font.size = Pt(10)

    sp = doc.add_paragraph()
    sp.paragraph_format.space_after = Pt(6)


def add_figure(doc, img_path, caption, width_in=6.2):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    run = p.add_run()
    run.add_picture(img_path, width=Inches(width_in))

    cp = doc.add_paragraph()
    cp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cp.paragraph_format.space_after = Pt(8)
    cr = cp.add_run(caption)
    cr.italic = True
    cr.bold = True
    cr.font.size = Pt(10.5)
    cr.font.color.rgb = SLATE


def build_front_matter(doc):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(24)
    r = p.add_run("LOVELY PROFESSIONAL UNIVERSITY\n")
    r.bold = True
    r.font.size = Pt(20)
    r.font.color.rgb = NAVY
    r2 = p.add_run("School of Computer Science and Engineering\nPhagwara, Punjab (India)")
    r2.font.size = Pt(13)
    r2.font.color.rgb = SLATE

    p2 = doc.add_paragraph()
    p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p2.paragraph_format.space_before = Pt(36)
    r3 = p2.add_run("PROJECT REPORT\n")
    r3.bold = True
    r3.font.size = Pt(16)
    r3.font.color.rgb = SLATE

    p3 = doc.add_paragraph()
    p3.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p3.paragraph_format.space_before = Pt(18)
    p3.paragraph_format.space_after = Pt(24)
    r4 = p3.add_run("EduStack: Automated Multi-Tier Learning Management System\nUsing Docker, Terraform, and Ansible")
    r4.bold = True
    r4.font.size = Pt(20)
    r4.font.color.rgb = NAVY

    p4 = doc.add_paragraph()
    p4.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p4.paragraph_format.space_after = Pt(30)
    r5 = p4.add_run("Submitted in partial fulfillment of the requirements for the course\nINT333 — DevOps Advance Configuration Management")
    r5.italic = True
    r5.font.size = Pt(12)

    add_styled_table(
        doc,
        ["Field", "Details"],
        [
            ["Student Name", "Harsh"],
            ["Registration Number", "12313978"],
            ["Roll Number", "17"],
            ["Section", "K302313"],
            ["Course Code & Title", "INT333 — DevOps Advance Configuration Management"],
            ["Faculty Supervisor", "Manpreet Kaur"],
            ["Project Type", "Individual Project"],
            ["Academic Term", "Autumn Term 2026–27"],
        ],
    )

    add_h1(doc, "Certificate")
    add_p(
        doc,
        "This is to certify that the project titled 'EduStack: Automated Multi-Tier Learning Management System Using Docker, Terraform, and Ansible' is an authentic record of work carried out by Harsh (Registration No. 12313978, Roll No. 17, Section K302313) under the supervision of Manpreet Kaur for the course INT333 — DevOps Advance Configuration Management at Lovely Professional University during the Autumn Term 2026–27.",
    )
    p_sig = doc.add_paragraph()
    p_sig.paragraph_format.space_before = Pt(48)
    p_sig.add_run("Supervisor Signature: ________________________          Date: ________________________")

    add_h1(doc, "Declaration")
    add_p(
        doc,
        "I hereby declare that the project work presented in this report titled 'EduStack: Automated Multi-Tier Learning Management System Using Docker, Terraform, and Ansible' has been prepared and implemented by me. All configurations, scripts, application code, and test results documented in this report were written and verified during this project. Any external documentation referenced for syntax and best practices is listed in the References section.",
    )
    p_dec = doc.add_paragraph()
    p_dec.paragraph_format.space_before = Pt(48)
    p_dec.add_run("Student Name: Harsh\nRegistration No.: 12313978\nSection: K302313")

    add_h1(doc, "Acknowledgement")
    add_p(
        doc,
        "I would like to express my sincere gratitude to my faculty supervisor, Manpreet Kaur, for her guidance, feedback, and encouragement throughout the INT333 DevOps Advance Configuration Management course. Her clear rubric and emphasis on real-world automation practices helped shape this project from a basic idea into a working end-to-end system.",
    )
    add_p(
        doc,
        "I am also thankful to the Department of Computer Science and Engineering at Lovely Professional University for providing the structured curriculum and learning resources around containerization, infrastructure as code, and configuration management.",
    )

    add_h1(doc, "Abstract")
    add_p(
        doc,
        "Setting up a multi-tier web application manually on servers takes time and often leads to mistakes. Even small differences between machines, such as a missed package or a mistyped database IP address, can cause the application to fail. The EduStack project solves this problem by automating the full setup of a Learning Management System (LMS) using Docker, Terraform, and Ansible.",
    )
    add_p(
        doc,
        "Instead of installing software by hand or relying on heavy virtual machines, EduStack uses Docker containers running on an isolated bridge network called edustack-net. Terraform handles the infrastructure layer: it creates the network, attaches a persistent volume for database storage, starts two Ubuntu containers (edustack-web and edustack-db), and automatically writes the Ansible inventory file with their assigned IP addresses. Ansible then connects directly to the containers using the Docker connection plugin—meaning no SSH setup is needed—and runs three roles: baseline (OS hardening and diagnostic tools), database (PostgreSQL 14 installation and schema seeding), and lms_app (building the Next.js LMS application and configuring Nginx as a reverse proxy).",
    )
    add_p(
        doc,
        "The resulting LMS portal is accessible at http://localhost:8081 and supports three interactive views: Student, Instructor, and Admin. Users can search courses, filter by category, view and check off course modules, enroll students, and create new courses stored in PostgreSQL. In addition, the Admin view displays live infrastructure telemetry such as container hostname, dynamic Docker IP, OS baseline status, and database connection health. Repeated playbook runs confirm full idempotency (changed=0, failed=0), and chaos testing verifies that database outages are detected immediately through the health endpoint and recover cleanly once restored.",
    )

    add_h1(doc, "Table of Contents")
    add_styled_table(
        doc,
        ["Section", "Title", "Description"],
        [
            ["Front Matter", "Certificate, Declaration, Acknowledgement, Abstract", "Academic formalities and project summary"],
            ["Chapter 1", "Introduction", "Background, motivation, objectives, and project scope"],
            ["Chapter 2", "Problem Statement & Tool Selection", "Manual setup issues, 2-tool DevOps choice, and app stack rationale"],
            ["Chapter 3", "System Architecture & Design", "Container topology, Draw.io diagrams, and component interaction"],
            ["Chapter 4", "Repository & Folder Structure", "Complete project tree and file-by-file responsibility matrix"],
            ["Chapter 5", "Infrastructure Provisioning (Terraform & Docker)", "Dockerfiles, Terraform HCL files, and dynamic inventory generation"],
            ["Chapter 6", "Configuration & App Orchestration (Ansible)", "Playbook structure, baseline, database, and lms_app roles"],
            ["Chapter 7", "EduStack LMS Application & UI Features", "Next.js APIs, PostgreSQL integration, and 7 UI feature screenshots"],
            ["Chapter 8", "Testing, Idempotency & Chaos Verification", "Deployment logs, idempotency check, and DB chaos test screenshot"],
            ["Chapter 9", "Challenges Faced & Troubleshooting", "Real engineering issues resolved during build and deployment"],
            ["Chapter 10", "Conclusion & Future Scope", "Key takeaways and future cloud/monitoring extensions"],
            ["References", "References", "Official tool documentation used in the project"],
        ],
    )

    add_h2(doc, "List of Figures")
    for item in [
        "Figure 3.1: EduStack Multi-Tier System Architecture (Draw.io -> JPEG)",
        "Figure 3.2: EduStack Automated Deployment Pipeline (Draw.io -> JPEG)",
        "Figure 3.3: EduStack PostgreSQL Entity-Relationship Schema (Draw.io -> JPEG)",
        "Figure 7.1: Initial Student Dashboard with KPIs and Seeded Courses",
        "Figure 7.2: Course Catalog Search and Category Filtering",
        "Figure 7.3: Expanded Course Card Showing Interactive Module Checklist",
        "Figure 7.4: Enroll Student Modal Form",
        "Figure 7.5: Admin Role View with Live DevOps Telemetry Strip",
        "Figure 7.6: Add New Course Modal Form",
        "Figure 7.7: Updated Course Catalog Persisting Newly Created Course",
        "Figure 8.1: Degraded LMS UI State During PostgreSQL Chaos Outage",
    ]:
        add_bullet(doc, item)


def build_chapters(doc):
    add_h1(doc, "Chapter 1: Introduction")
    add_h2(doc, "1.1 Background")
    add_p(
        doc,
        "In many traditional college labs and small IT teams, setting up a web application still happens step by step in a terminal. An administrator creates a virtual machine or container, runs package updates, installs a database, edits configuration files by hand, copies application code, and starts a web server. When a single machine is involved, this manual approach feels manageable. However, as soon as the application is split into separate tiers—such as a dedicated web server and a dedicated database server—manual steps quickly become slow and unreliable.",
    )
    add_p(
        doc,
        "A common issue in manual server setup is configuration drift. One developer may install a diagnostic utility or tweak a database setting on one server without recording the change. Weeks later, when a second server is created, it behaves differently from the first. Another common problem is hardcoding IP addresses into application configuration files. Whenever a container or virtual machine restarts and receives a new IP address, the application breaks until someone manually updates the file.",
    )
    add_h2(doc, "1.2 Project Overview")
    add_p(
        doc,
        "EduStack is an automated Learning Management System (LMS) built to demonstrate how modern DevOps tools remove manual guesswork from multi-tier deployments. Instead of setting up servers by hand, the entire environment—from the private network and database volume to the Next.js web interface—is defined as code and launched with a single command.",
    )
    add_p(
        doc,
        "The project runs locally on Docker Desktop without requiring cloud credits or heavy virtual machines. It pairs two core DevOps tools that complement each other cleanly: Terraform for provisioning infrastructure and Ansible for configuring the operating system, database, and web application. To make the project easy to run on Windows as well as Linux, both tools are packaged inside a lightweight control container called edustack-control.",
    )
    add_h2(doc, "1.3 Project Objectives")
    for title, desc in [
        ("Automated Infrastructure Provisioning: ", "Use Terraform with the Docker provider to create an isolated bridge network, persistent database volume, and dedicated web and database containers."),
        ("Dynamic State Handoff: ", "Eliminate hardcoded IP addresses by using Terraform templates to generate Ansible's inventory.ini file automatically after containers start."),
        ("OS Baseline Hardening: ", "Use an Ansible baseline role to enforce a standard operator account, a compliance login banner (/etc/motd), and essential diagnostic tools across every node."),
        ("Idempotent Application & Database Deployment: ", "Configure PostgreSQL 14, seed initial LMS courses and enrollments, build the Next.js application, and serve it through Nginx so repeated runs make zero unwanted changes."),
        ("Interactive LMS Portal with Live Telemetry: ", "Provide a working Student, Instructor, and Admin web dashboard backed by PostgreSQL, complete with a real-time health endpoint (/api/health)."),
    ]:
        add_bullet(doc, desc, bold_prefix=title)

    add_h2(doc, "1.4 Scope of the Project")
    add_p(
        doc,
        "The project covers a complete local multi-tier LMS deployment executed on a single developer machine running Docker Desktop. It includes infrastructure creation, OS baseline setup, PostgreSQL schema initialization, Next.js production compilation, Nginx reverse proxying, one-command teardown, idempotency verification, and database failure testing. Cloud deployment (such as AWS EC2) is outside the current local execution scope, though the modular Terraform and Ansible structure makes cloud migration straightforward in the future.",
    )

    add_h1(doc, "Chapter 2: Problem Statement & Tool Selection")
    add_h2(doc, "2.1 Core Operational Problems Addressed")
    add_p(
        doc,
        "Before writing any code, it is important to understand the exact problems EduStack was designed to solve:",
    )
    add_bullet(doc, "Manual terminal installations cannot easily be repeated identically across machines or semesters.", bold_prefix="1. Repeatability: ")
    add_bullet(doc, "Copying dynamic container IP addresses by hand into .env files causes frequent connection errors.", bold_prefix="2. Manual IP Wiring: ")
    add_bullet(doc, "Running ad-hoc shell scripts multiple times often fails or duplicates rows in a database.", bold_prefix="3. Lack of Idempotency: ")
    add_bullet(doc, "Requiring students to install Terraform, Ansible, Python, and Node.js directly on Windows creates setup friction.", bold_prefix="4. Host Tooling Friction: ")

    add_h2(doc, "2.2 Why Only Two DevOps Tools: Terraform + Ansible")
    add_p(
        doc,
        "In the broader DevOps ecosystem, teams often hear about Terraform, Puppet, Ansible, and Nagios together. While all four tools are valuable in large enterprises, Puppet and Ansible overlap in the configuration management space. Ansible can enforce operating system baselines (creating users, setting /etc/motd, installing packages) just like Puppet, while also handling multi-step application builds and database seeding.",
    )
    add_p(
        doc,
        "For EduStack, choosing Terraform and Ansible gives a clean two-tool architecture with zero overlap. Terraform owns the outside of the containers (networks, volumes, container creation, port mapping), while Ansible owns the inside of the containers (OS hardening, PostgreSQL setup, Next.js build, and Nginx configuration). Health visibility is built directly into the application via /api/health and the Admin telemetry strip.",
    )
    add_styled_table(
        doc,
        ["Technology", "Layer", "Role in EduStack", "Why Selected"],
        [
            ["Docker Desktop", "Container Runtime", "Runs isolated Linux containers on Windows without VMs", "Lightweight, fast startup, no hypervisor overhead"],
            ["Terraform", "Infrastructure as Code", "Creates edustack-net, edustack_pgdata, containers, and inventory.ini", "Declarative state tracking and clean destroy support"],
            ["Ansible", "Configuration Management", "Runs baseline, database, and lms_app roles via community.docker", "Agentless, readable YAML, idempotent execution"],
            ["Next.js 14", "Web Application", "Serves Student/Instructor/Admin LMS UI and REST APIs", "Modern React UI with built-in server API routes"],
            ["PostgreSQL 14", "Database Tier", "Stores courses, students, enrollments, and lessons", "Reliable relational SQL database with volume persistence"],
            ["Nginx", "Reverse Proxy", "Routes port 80 external traffic to Next.js on port 3000", "Production-standard HTTP proxy and clean port exposure"],
        ],
    )

    add_h1(doc, "Chapter 3: System Architecture & Design")
    add_h2(doc, "3.1 Multi-Tier Container Topology")
    add_p(
        doc,
        "EduStack separates the web tier and database tier into two distinct Ubuntu 22.04 containers attached to a private Docker bridge network named edustack-net (subnet 172.28.0.0/16). Only the web container exposes an external port (host port 8081 mapped to container port 80). The PostgreSQL container (edustack-db) does not expose port 5432 to the host machine; instead, only containers inside edustack-net can reach it over the private bridge network.",
    )
    add_p(
        doc,
        "To avoid requiring WSL2 or local Linux tool installations on Windows, EduStack introduces a third temporary container called edustack-control. When the user runs deploy.ps1 (or deploy.sh), Docker launches edustack-control with the project directory mounted at /workspace and the Docker socket mounted at /var/run/docker.sock. Inside this container, Terraform provisions the target nodes and Ansible configures them directly over the Docker socket.",
    )
    add_figure(
        doc,
        os.path.join(DIAGRAMS_DIR, "system_architecture.jpg"),
        "Figure 3.1: EduStack Multi-Tier System Architecture (Generated from system_architecture.drawio)",
    )
    add_p(
        doc,
        "As shown in Figure 3.1, the operator interacts with the system from two entry points: running deploy.ps1 in PowerShell to trigger the automation pipeline, and opening http://localhost:8081 in a web browser to use the LMS. Inside edustack-net, edustack-web communicates with edustack-db over TCP port 5432, while edustack-db stores its data files on the named Docker volume edustack_pgdata.",
    )

    add_h2(doc, "3.2 End-to-End Deployment Pipeline")
    add_p(
        doc,
        "The deployment workflow is strictly sequential so each stage relies on verified output from the previous stage. If any command fails, the script exits immediately due to strict error trapping.",
    )
    add_figure(
        doc,
        os.path.join(DIAGRAMS_DIR, "deployment_pipeline.jpg"),
        "Figure 3.2: EduStack Automated Deployment Pipeline (Generated from deployment_pipeline.drawio)",
    )
    add_p(
        doc,
        "Figure 3.2 illustrates the five stages of execution. Stage 0 builds the control and base node images if they are not already cached. Stage 1 runs Terraform to create the network, volume, containers, and dynamic inventory. Stage 2 runs Ansible's baseline role on both containers. Stage 3 installs and seeds PostgreSQL on edustack-db. Finally, Stage 4 builds the Next.js LMS application and starts Nginx on edustack-web.",
    )

    add_h2(doc, "3.3 Relational Database Schema")
    add_p(
        doc,
        "The LMS data model uses four normalized tables inside the edustack_lms database: courses, students, enrollments, and lessons. Foreign keys with ON DELETE CASCADE ensure referential integrity if a course or student record is removed.",
    )
    add_figure(
        doc,
        os.path.join(DIAGRAMS_DIR, "database_schema.jpg"),
        "Figure 3.3: EduStack PostgreSQL Entity-Relationship Schema (Generated from database_schema.drawio)",
    )
    add_p(
        doc,
        "As shown in Figure 3.3, one course can have many lessons (1:N) and many enrollments (1:N). Students are linked to courses through the enrollments junction table, which also enforces a UNIQUE(student_id, course_id) constraint so the same student cannot accidentally be enrolled twice in the same course.",
    )

    add_h1(doc, "Chapter 4: Repository & Folder Structure")
    add_h2(doc, "4.1 Project Directory Tree")
    add_p(
        doc,
        "The repository is organized by operational responsibility. Infrastructure code, configuration playbooks, application source code, test scripts, and documentation each live in dedicated folders.",
    )
    add_code_block(
        doc,
        """devops-ca/
├── README.md
├── .gitignore
├── deploy.ps1
├── destroy.ps1
├── deploy.sh
├── destroy.sh
├── docker/
│   ├── control/
│   │   └── Dockerfile
│   └── ubuntu-base/
│       └── Dockerfile
├── terraform/
│   ├── versions.tf
│   ├── variables.tf
│   ├── main.tf
│   ├── outputs.tf
│   └── templates/
│       └── inventory.ini.tftpl
├── ansible/
│   ├── ansible.cfg
│   ├── inventory.ini
│   ├── site.yml
│   └── roles/
│       ├── baseline/tasks/main.yml
│       ├── database/
│       │   ├── files/seed.sql
│       │   └── tasks/main.yml
│       └── lms_app/
│           ├── handlers/main.yml
│           ├── tasks/main.yml
│           └── templates/
│               ├── env.local.j2
│               └── nginx-lms.conf.j2
├── app/
│   ├── package.json
│   ├── next.config.mjs
│   ├── tsconfig.json
│   └── src/
│       ├── lib/db.ts
│       └── app/
│           ├── layout.tsx
│           ├── globals.css
│           ├── page.tsx
│           └── api/
│               ├── health/route.ts
│               ├── courses/route.ts
│               ├── enrollments/route.ts
│               └── lessons/[id]/route.ts
├── tests/
│   ├── verify_idempotency.sh
│   ├── chaos_stop_db.sh
│   └── chaos_stop_web.sh
└── docs/
    ├── diagrams/
    ├── screenshots/
    └── build_report.py""",
    )

    add_h2(doc, "4.2 File Responsibility Matrix")
    add_styled_table(
        doc,
        ["File / Folder", "Purpose"],
        [
            [".gitignore", "Excludes Terraform state files, generated inventory.ini, node_modules, and .next build cache from Git."],
            ["deploy.ps1 / deploy.sh", "One-command wrappers that build images if missing and execute Terraform + Ansible inside edustack-control."],
            ["destroy.ps1 / destroy.sh", "Tears down all Terraform-managed containers and networks and removes generated inventory.ini."],
            ["docker/control/Dockerfile", "Builds edustack-control:latest with Terraform 1.9.8, Ansible, Docker CLI, and community.docker."],
            ["docker/ubuntu-base/Dockerfile", "Builds edustack-node:22.04 with Python 3, sudo, curl, ping, and fast Azure Ubuntu apt mirrors."],
            ["terraform/main.tf", "Declares edustack-net, edustack_pgdata, edustack-db, edustack-web, and local_file inventory output."],
            ["ansible/site.yml", "Master playbook coordinating baseline, database, and lms_app roles across target containers."],
            ["app/src/app/page.tsx", "Frontend React dashboard for EduStack LMS with Student, Instructor, and Admin views."],
            ["tests/*.sh", "Scripts for verifying Ansible idempotency (changed=0) and simulating database/web outages."],
        ],
    )

    add_h1(doc, "Chapter 5: Infrastructure Provisioning (Terraform & Docker)")
    add_h2(doc, "5.1 Control and Target Node Dockerfiles")
    add_p(
        doc,
        "During initial testing on Windows, default Ubuntu mirrors (archive.ubuntu.com and security.ubuntu.com) experienced intermittent connection timeouts from inside Docker Desktop containers. To make package installation fast and reliable, the base node Dockerfile switches /etc/apt/sources.list to azure.archive.ubuntu.com and pre-installs Python 3 so Ansible can execute immediately.",
    )
    add_code_block(
        doc,
        """FROM ubuntu:22.04
ENV DEBIAN_FRONTEND=noninteractive
RUN sed -i -E 's|http://(archive|security)\\.ubuntu\\.com/ubuntu|http://azure.archive.ubuntu.com/ubuntu|g' /etc/apt/sources.list && \\
    apt-get update && \\
    apt-get install -y --no-install-recommends \\
      python3 python3-apt sudo iputils-ping ca-certificates curl && \\
    rm -rf /var/lib/apt/lists/*
CMD ["sleep", "infinity"]""",
    )

    add_h2(doc, "5.2 Terraform Provider Pinning and Network Isolation")
    add_p(
        doc,
        "Terraform pins kreuzwerker/docker (~> 3.0.2) and hashicorp/local (~> 2.5) inside terraform/versions.tf so every run uses compatible provider binaries. In terraform/main.tf, the bridge network specifies both the subnet (172.28.0.0/16) and the explicit gateway (172.28.0.1). Setting the gateway explicitly prevents Terraform from detecting spurious network drift on subsequent runs.",
    )
    add_code_block(
        doc,
        """resource "docker_network" "edustack_net" {
  name   = "edustack-net"
  driver = "bridge"
  ipam_config {
    subnet  = var.subnet_cidr
    gateway = "172.28.0.1"
  }
}""",
    )

    add_h2(doc, "5.3 Dynamic Inventory Generation")
    add_p(
        doc,
        "Rather than typing container IP addresses manually, Terraform uses a local_file resource paired with templates/inventory.ini.tftpl. Once Docker assigns private IP addresses to edustack-db and edustack-web, Terraform writes them directly into ansible/inventory.ini with ansible_connection=docker.",
    )
    add_code_block(
        doc,
        """[edustack_db]
${db_name} ansible_connection=docker ansible_user=root container_ip=${db_ip}

[edustack_web]
${web_name} ansible_connection=docker ansible_user=root container_ip=${web_ip}

[edustack:children]
edustack_db
edustack_web""",
    )

    add_h2(doc, "5.4 Container Resource & Volume Configuration (main.tf)")
    add_p(
        doc,
        "In terraform/main.tf, the edustack_db container mounts the named volume edustack_pgdata at /var/lib/postgresql so course and enrollment records survive container replacements. Meanwhile, edustack_web maps internal port 80 to host port 8081 so the operator can open the application in a browser.",
    )
    add_code_block(
        doc,
        """resource "docker_volume" "pgdata" {
  name = "edustack_pgdata"
}

resource "docker_container" "edustack_db" {
  name     = "edustack-db"
  hostname = "edustack-db"
  image    = data.docker_image.base_node.id
  restart  = "unless-stopped"
  networks_advanced { name = docker_network.edustack_net.name }
  volumes {
    volume_name    = docker_volume.pgdata.name
    container_path = "/var/lib/postgresql"
  }
}""",
    )

    add_h2(doc, "5.5 One-Command Orchestration Wrappers (deploy.ps1 & destroy.ps1)")
    add_p(
        doc,
        "To make deployment effortless on Windows PowerShell without installing Terraform or Ansible on the host, deploy.ps1 checks whether edustack-control:latest and edustack-node:22.04 exist locally, builds them via standard input if missing, and launches edustack-control with /var/run/docker.sock and the project workspace mounted.",
    )
    add_code_block(
        doc,
        """docker run --rm `
  -v /var/run/docker.sock:/var/run/docker.sock `
  -v "${Root}:/workspace" `
  edustack-control:latest `
  bash -c $Pipeline""",
    )

    add_h1(doc, "Chapter 6: Configuration & Application Orchestration (Ansible)")
    add_h2(doc, "6.1 Playbook Structure and Connection Model")
    add_p(
        doc,
        "Because Ansible connects via the community.docker plugin, no SSH daemon or key exchange is required inside the containers. The master playbook ansible/site.yml runs three targeted plays in order: baseline across all nodes, database on edustack_db, and lms_app on edustack_web.",
    )
    add_h2(doc, "6.2 Role 1: OS Baseline Hardening (baseline)")
    add_p(
        doc,
        "The baseline role ensures every node has diagnostic utilities (curl, net-tools, procps), creates a standard operator account named lmsadmin with a bash shell, and writes a uniform compliance banner to /etc/motd. If someone edits or deletes /etc/motd, re-running the playbook restores the banner automatically. Next.js also reads /etc/motd in /api/health to report whether the OS baseline is enforced.",
    )
    add_h2(doc, "6.3 Role 2: PostgreSQL Database Tier (database)")
    add_p(
        doc,
        "The database role installs PostgreSQL 14, detects the installed version under /usr/lib/postgresql, initializes the cluster if missing, configures listen_addresses = '*' in postgresql.conf, and allows MD5-authenticated connections from the 172.28.0.0/16 container subnet in pg_hba.conf.",
    )
    add_p(
        doc,
        "To guarantee idempotency, the role checks whether the edustack user, the edustack_lms database, and the courses table already exist before running creation or seed commands. On a second run, all creation and seeding tasks are cleanly skipped.",
    )
    add_code_block(
        doc,
        """CREATE TABLE IF NOT EXISTS courses (
  id SERIAL PRIMARY KEY,
  code VARCHAR(32) UNIQUE NOT NULL,
  title VARCHAR(255) NOT NULL,
  instructor VARCHAR(255) NOT NULL,
  category VARCHAR(100) NOT NULL,
  description TEXT NOT NULL DEFAULT ''
);

INSERT INTO courses (code, title, instructor, category, description)
VALUES
  ('INT333', 'DevOps Advance Configuration Management', 'Manpreet Kaur', 'DevOps', '...'),
  ('INT334', 'Containerized Cloud Architecture', 'Dr. Arjun Mehta', 'Cloud', '...'),
  ('CSE402', 'Database Systems & PostgreSQL', 'Prof. Neha Sharma', 'Databases', '...')
ON CONFLICT (code) DO NOTHING;""",
    )
    add_h2(doc, "6.4 Role 3: Next.js LMS & Nginx Proxy (lms_app)")
    add_p(
        doc,
        "The lms_app role installs Nginx and Node.js 20 LTS, copies the Next.js source files to /opt/edustack, and renders .env.local using the dynamic IP address of edustack-db from hostvars['edustack-db']['container_ip']. To keep repeated Ansible runs idempotent (changed=0), the initial deployment timestamp is saved once in /opt/edustack/.deploy_ts using creates:, and npm install && npm run build only runs when source files or .env.local change.",
    )
    add_code_block(
        doc,
        """server {
    listen 80 default_server;
    server_name _;

    location / {
        proxy_pass http://127.0.0.1:3000;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
        proxy_set_header Host $host;
    }
}""",
    )

    add_h1(doc, "Chapter 7: EduStack LMS Application & UI Features")
    add_h2(doc, "7.1 Backend REST API Endpoints")
    add_p(
        doc,
        "The Next.js App Router serves both the React frontend and four server-side API endpoints backed by a shared PostgreSQL connection pool (app/src/lib/db.ts):",
    )
    add_styled_table(
        doc,
        ["Endpoint", "Method", "Behavior"],
        [
            ["/api/health", "GET", "Runs SELECT 1 on PostgreSQL, reads container hostname, IP, /etc/motd status, and returns HTTP 200 (ok) or HTTP 503 (degraded)."],
            ["/api/courses", "GET", "Returns all courses with aggregated enrollment counts, lesson counts, and completion counts."],
            ["/api/courses", "POST", "Validates input, inserts a new course into PostgreSQL, and creates two default starter modules."],
            ["/api/enrollments", "POST", "Upserts a student record by email and creates a course enrollment entry."],
            ["/api/lessons/[id]", "PATCH", "Toggles the completed boolean flag for a specific lesson module and persists it in PostgreSQL."],
        ],
    )

    add_h2(doc, "7.2 Feature-by-Feature UI Walkthrough")
    features = [
        (
            "01_student_dashboard.png",
            "Figure 7.1: Initial Student Dashboard with KPIs and Seeded Courses",
            "Figure 7.1 shows the default Student view upon opening http://localhost:8081. The top navigation bar displays the EduStack brand badge, the three-way role switcher (Student, Instructor, Admin), and a live green 'DB: Connected' status indicator. Below the navbar, four KPI cards summarize Total Courses, Active Enrollments, Modules Completed, and the Active View Role. The main grid displays the seeded courses (INT333, INT334, CSE402) with category tags, instructor names, enrollment counts, and completion progress bars.",
        ),
        (
            "02_search_and_filter.png",
            "Figure 7.2: Course Catalog Search and Category Filtering",
            "Figure 7.2 demonstrates real-time client filtering. Typing 'DevOps' into the search bar (or selecting a category from the dropdown) immediately narrows the visible course cards to matching entries without reloading the page. This allows students and instructors to locate specific subjects quickly as the catalog grows.",
        ),
        (
            "03_course_modules.png",
            "Figure 7.3: Expanded Course Card Showing Interactive Module Checklist",
            "Figure 7.3 shows an expanded course card after clicking 'View Modules (3)' on INT333. Each module renders as an interactive checkbox backed by PATCH /api/lessons/[id]. Checking or unchecking a module updates PostgreSQL immediately, recalculates the course completion percentage bar, and updates the global 'Modules Completed' KPI card.",
        ),
        (
            "04_enroll_modal.png",
            "Figure 7.4: Enroll Student Modal Form",
            "Figure 7.4 displays the '+ Enroll Student' modal dialog. Users enter a student's name, email address, and select a target course from the dropdown. Submitting the form sends a POST request to /api/enrollments, registers the student in PostgreSQL, and increments the course's enrollment counter.",
        ),
        (
            "05_admin_telemetry.png",
            "Figure 7.5: Admin Role View with Live DevOps Telemetry Strip",
            "Figure 7.5 shows the dashboard switched to the 'Admin' role. In addition to exposing the '+ Add Course' button, the Admin view reveals a four-column DevOps telemetry strip at the top of the page. It displays live runtime metadata fetched from /api/health: Container Hostname (edustack-web), Dynamic Docker IP (172.28.0.2), OS Baseline (/etc/motd: Enforced), and the initial deployment timestamp.",
        ),
        (
            "06_add_course_modal.png",
            "Figure 7.6: Add New Course Modal Form",
            "Figure 7.6 shows the '+ Add Course' modal available to Instructor and Admin roles. Here, a new course (INT501 — GitOps & CI/CD) is entered with its instructor name, category, and description. Submitting the form calls POST /api/courses and automatically provisions two starter modules in PostgreSQL.",
        ),
        (
            "07_updated_catalog.png",
            "Figure 7.7: Updated Course Catalog Persisting Newly Created Course",
            "Figure 7.7 confirms that the newly created INT501 course appears in the catalog and persists across page reloads. Total Courses increments accordingly, demonstrating full end-to-end persistence from the React UI through Next.js API routes into the PostgreSQL volume.",
        ),
    ]

    for fname, cap, desc in features:
        add_figure(doc, os.path.join(SCREENSHOTS_DIR, fname), cap)
        add_p(doc, desc)

    add_h1(doc, "Chapter 8: Testing, Idempotency & Chaos Verification")
    add_h2(doc, "8.1 Verification Test Matrix")
    add_styled_table(
        doc,
        ["Test ID", "Test Case", "Execution Method", "Observed Result"],
        [
            ["TC-01", "End-to-End Provisioning & Build", ".\\deploy.ps1", "Passed (exit 0); edustack-db ok=22, edustack-web ok=21"],
            ["TC-02", "API Health & Seed Verification", "GET /api/health & /api/courses", "HTTP 200; database: connected; 3 courses, 7 lessons, 4 enrollments"],
            ["TC-03", "Ansible Idempotency", "Re-run ansible-playbook site.yml", "Passed; edustack-db changed=0, edustack-web changed=0, failed=0"],
            ["TC-04", "Database Outage Chaos Test", "Stop PostgreSQL on edustack-db", "/api/health returned HTTP 503 (database: unavailable); UI showed red badge"],
            ["TC-05", "Database Recovery", "Start PostgreSQL on edustack-db", "/api/health returned HTTP 200 (database: connected); UI recovered"],
            ["TC-06", "Browser E2E Persistence", "Create course, enroll, toggle lesson, reload", "All changes persisted in PostgreSQL with 0 console/network errors"],
        ],
    )

    add_h2(doc, "8.2 Idempotency Verification Output")
    add_p(
        doc,
        "Idempotency means running the automation playbook a second time produces no unnecessary changes when the system is already in its desired state. Running ansible-playbook -i inventory.ini site.yml after initial deployment produced the following recap:",
    )
    add_code_block(
        doc,
        """PLAY RECAP *********************************************************************
edustack-db  : ok=15   changed=0   unreachable=0   failed=0   skipped=7
edustack-web : ok=16   changed=0   unreachable=0   failed=0   skipped=5""",
    )

    add_h2(doc, "8.3 Database Chaos Outage & Recovery")
    add_p(
        doc,
        "To verify fault detection, PostgreSQL was intentionally stopped inside edustack-db using 'docker exec edustack-db service postgresql stop'. Immediately, /api/health responded with HTTP 503 and database: unavailable, and the web UI switched its status pill to red.",
    )
    add_figure(
        doc,
        os.path.join(SCREENSHOTS_DIR, "08_db_chaos_degraded.png"),
        "Figure 8.1: Degraded LMS UI State During PostgreSQL Chaos Outage",
    )
    add_p(
        doc,
        "As shown in Figure 8.1, the application handles database downtime gracefully without crashing the web server. The header pill turns red ('DB: Unavailable') to alert operators immediately. Once PostgreSQL was restarted, refreshing the page restored 'DB: Connected' (HTTP 200) along with all stored courses and enrollments from the persistent edustack_pgdata volume.",
    )

    add_h1(doc, "Chapter 9: Challenges Faced & Troubleshooting")
    add_p(
        doc,
        "Building and running a multi-container automation pipeline on Windows surfaced several practical issues. Documenting these problems and their solutions is useful for anyone reproducing the setup:",
    )
    add_styled_table(
        doc,
        ["Issue Encountered", "Root Cause", "Resolution Applied"],
        [
            ["docker build failed with 'unable to evaluate symlinks: Access is denied'", "The project folder is inside OneDrive Desktop, which uses Windows cloud reparse points.", "Changed deploy.ps1/deploy.sh to pipe the Dockerfile via standard input (Get-Content -Raw ... | docker build -)."],
            ["apt-get update timed out inside containers", "Default archive.ubuntu.com and security.ubuntu.com mirrors were unreachable or slow from the bridge network.", "Updated docker/ubuntu-base/Dockerfile to replace both mirrors with azure.archive.ubuntu.com."],
            ["pg_createcluster failed on container rebuild", "The persistent edustack_pgdata volume kept /var/lib/postgresql/14/main while /etc/postgresql inside the new container was empty.", "Added a check in Ansible database/tasks/main.yml to clear stale cluster directories only when postgresql.conf is missing."],
            ["Next.js TypeScript build failed on 'pg'", "Missing TypeScript type definitions for the pg package.", "Added @types/pg to app/package.json devDependencies."],
            ["Ansible ignored ansible.cfg in /workspace/ansible", "Docker bind mounts on Windows appear world-writable (0777), so Ansible skips local ansible.cfg for security.", "Explicitly exported ANSIBLE_CONFIG=/workspace/ansible/ansible.cfg in deploy.ps1, deploy.sh, and verify_idempotency.sh."],
        ],
    )

    add_h1(doc, "Chapter 10: Conclusion & Future Scope")
    add_h2(doc, "10.1 Conclusion")
    add_p(
        doc,
        "The EduStack project successfully demonstrates how Terraform and Ansible work together on Docker to automate a complete multi-tier Learning Management System. By separating infrastructure provisioning from OS and application configuration, the pipeline removes manual IP wiring, enforces consistent OS baselines, and delivers a working Next.js + PostgreSQL application in a repeatable, idempotent manner.",
    )
    add_h2(doc, "10.2 Future Scope")
    add_bullet(doc, "Swap the Terraform Docker provider for the AWS or Azure provider to deploy the same Ansible roles onto cloud virtual machines.", bold_prefix="Cloud Migration: ")
    add_bullet(doc, "Connect Nagios Core or Prometheus + Grafana to poll /api/health on a schedule and send email or Slack alerts.", bold_prefix="External Alerting: ")
    add_bullet(doc, "Trigger tests/verify_idempotency.sh automatically on every GitHub pull request using GitHub Actions.", bold_prefix="CI/CD Integration: ")

    add_h1(doc, "References")
    for idx, ref in enumerate(
        [
            "HashiCorp. Terraform Documentation: Configuration Language and Docker Provider (kreuzwerker/docker). https://developer.hashicorp.com/terraform/docs",
            "Red Hat Inc. Ansible Community Documentation: Playbooks, Roles, and community.docker Connection Plugin. https://docs.ansible.com/ansible/latest/index.html",
            "Docker Inc. Docker Engine & Bridge Networking Documentation. https://docs.docker.com/network/drivers/bridge/",
            "Vercel. Next.js 14 App Router and Route Handlers Documentation. https://nextjs.org/docs",
            "The PostgreSQL Global Development Group. PostgreSQL 14 Documentation. https://www.postgresql.org/docs/14/",
        ],
        start=1,
    ):
        add_p(doc, f"[{idx}] {ref}")


def main():
    doc = Document()
    setup_styles(doc)
    build_front_matter(doc)
    build_chapters(doc)
    doc.save(OUTPUT_PATH)

    word_count = sum(len(p.text.split()) for p in doc.paragraphs)
    table_count = len(doc.tables)
    print(f"Generated: {OUTPUT_PATH}")
    print(f"Paragraphs: {len(doc.paragraphs)}, Tables: {table_count}, Words: {word_count}")


if __name__ == "__main__":
    main()
