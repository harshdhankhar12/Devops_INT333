import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DIAGRAMS_DIR = os.path.join(BASE_DIR, "diagrams")
SCREENSHOTS_DIR = os.path.join(BASE_DIR, "screenshots")
OUTPUT_PATH = os.path.join(BASE_DIR, "EduStack_INT333_Presentation.pptx")

BG_DARK = RGBColor(0x0B, 0x11, 0x20)
NAVY = RGBColor(0x1B, 0x36, 0x5D)
CARD_BG = RGBColor(0xF8, 0xFA, 0xFC)
CARD_BORDER = RGBColor(0xCB, 0xD5, 0xE1)
ACCENT = RGBColor(0x25, 0x63, 0xEB)
GREEN = RGBColor(0x05, 0x96, 0x69)
TEXT_DARK = RGBColor(0x0F, 0x17, 0x2A)
TEXT_MUTED = RGBColor(0x47, 0x55, 0x69)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
LIGHT_BLUE = RGBColor(0xBF, 0xDB, 0xFE)


def add_run_text(p, text):
    r = p.add_run()
    r.text = text
    return r


def add_header(slide, title, subtitle, slide_num):
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(1.15))
    bar.fill.solid()
    bar.fill.fore_color.rgb = NAVY
    bar.line.fill.background()

    accent = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(1.15), Inches(13.333), Inches(0.06))
    accent.fill.solid()
    accent.fill.fore_color.rgb = ACCENT
    accent.line.fill.background()

    tb = slide.shapes.add_textbox(Inches(0.65), Inches(0.16), Inches(10.8), Inches(0.9))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    r = add_run_text(p, title)
    r.font.name = "Calibri"
    r.font.size = Pt(28)
    r.font.bold = True
    r.font.color.rgb = WHITE

    p2 = tf.add_paragraph()
    r2 = add_run_text(p2, subtitle)
    r2.font.name = "Calibri"
    r2.font.size = Pt(14)
    r2.font.color.rgb = LIGHT_BLUE

    num_box = slide.shapes.add_textbox(Inches(11.9), Inches(0.36), Inches(0.9), Inches(0.4))
    np = num_box.text_frame.paragraphs[0]
    np.alignment = PP_ALIGN.RIGHT
    nr = add_run_text(np, f"{slide_num} / 8")
    nr.font.name = "Calibri"
    nr.font.size = Pt(13)
    nr.font.bold = True
    nr.font.color.rgb = LIGHT_BLUE


def add_card(slide, left, top, width, height, title, bullets, title_color=NAVY):
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    card.fill.solid()
    card.fill.fore_color.rgb = CARD_BG
    card.line.color.rgb = CARD_BORDER
    card.line.width = Pt(1.2)

    tb = slide.shapes.add_textbox(Inches(left + 0.28), Inches(top + 0.22), Inches(width - 0.56), Inches(height - 0.44))
    tf = tb.text_frame
    tf.word_wrap = True

    p0 = tf.paragraphs[0]
    p0.space_after = Pt(10)
    r0 = add_run_text(p0, title)
    r0.font.name = "Calibri"
    r0.font.size = Pt(18)
    r0.font.bold = True
    r0.font.color.rgb = title_color

    for b_prefix, b_text in bullets:
        p = tf.add_paragraph()
        p.space_after = Pt(9)
        if b_prefix:
            rp = add_run_text(p, f"• {b_prefix} ")
            rp.font.name = "Calibri"
            rp.font.size = Pt(14.5)
            rp.font.bold = True
            rp.font.color.rgb = TEXT_DARK
            rt = add_run_text(p, b_text)
        else:
            rt = add_run_text(p, f"• {b_text}")
        rt.font.name = "Calibri"
        rt.font.size = Pt(14.5)
        rt.font.color.rgb = TEXT_MUTED


def build_presentation():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]

    s1 = prs.slides.add_slide(blank)
    bg = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(7.5))
    bg.fill.solid()
    bg.fill.fore_color.rgb = BG_DARK
    bg.line.fill.background()

    top_bar = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.15))
    top_bar.fill.solid()
    top_bar.fill.fore_color.rgb = ACCENT
    top_bar.line.fill.background()

    badge = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.9), Inches(1.05), Inches(4.8), Inches(0.5))
    badge.fill.solid()
    badge.fill.fore_color.rgb = ACCENT
    badge.line.fill.background()
    btf = badge.text_frame.paragraphs[0]
    btf.alignment = PP_ALIGN.CENTER
    br = add_run_text(btf, "INT333 — DevOps Advance Configuration Management")
    br.font.name = "Calibri"
    br.font.size = Pt(14)
    br.font.bold = True
    br.font.color.rgb = WHITE

    tbox = s1.shapes.add_textbox(Inches(0.9), Inches(1.85), Inches(11.5), Inches(2.2))
    ttf = tbox.text_frame
    ttf.word_wrap = True
    tp = ttf.paragraphs[0]
    tr = add_run_text(tp, "EduStack: Automated Multi-Tier\nLearning Management System")
    tr.font.name = "Calibri"
    tr.font.size = Pt(44)
    tr.font.bold = True
    tr.font.color.rgb = WHITE

    sp = ttf.add_paragraph()
    sp.space_before = Pt(12)
    sr = add_run_text(sp, "Built with Docker, Terraform, Ansible, Next.js 14, and PostgreSQL 14")
    sr.font.name = "Calibri"
    sr.font.size = Pt(19)
    sr.font.color.rgb = LIGHT_BLUE

    info = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.9), Inches(4.75), Inches(11.5), Inches(1.9))
    info.fill.solid()
    info.fill.fore_color.rgb = RGBColor(0x11, 0x18, 0x27)
    info.line.color.rgb = RGBColor(0x27, 0x35, 0x49)
    itb = s1.shapes.add_textbox(Inches(1.2), Inches(4.95), Inches(10.9), Inches(1.5))
    itf = itb.text_frame
    itf.word_wrap = True
    for idx, line in enumerate([
        "Student: Harsh   |   Reg. No: 12313978   |   Roll No: 17   |   Section: K302313",
        "Faculty Supervisor: Manpreet Kaur   |   Lovely Professional University (2026–27)",
        "One-Command Launch: .\\run.bat   |   Live URL: http://localhost:8081",
    ]):
        ip = itf.paragraphs[0] if idx == 0 else itf.add_paragraph()
        ip.space_after = Pt(8)
        ir = add_run_text(ip, line)
        ir.font.name = "Calibri"
        ir.font.size = Pt(16)
        ir.font.color.rgb = WHITE

    s2 = prs.slides.add_slide(blank)
    add_header(s2, "What Is EduStack & Why Did We Build It?", "Understanding the project goal and the problems with manual server setup", 2)
    add_card(
        s2, 0.6, 1.55, 5.9, 5.4, "What This Project Is",
        [
            ("Automated LMS Portal:", "A working Learning Management System with courses, modules, and student enrollments."),
            ("Multi-Tier Design:", "Separates Web UI (Next.js + Nginx) and Database (PostgreSQL) into isolated containers."),
            ("3 User Roles:", "Supports Student, Instructor, and Admin views with live system health telemetry."),
            ("One-Command Setup:", "Runs from a single command (.\\run.bat) with zero manual server steps."),
        ],
    )
    add_card(
        s2, 6.8, 1.55, 5.9, 5.4, "Why We Needed Automation",
        [
            ("Manual Setup Is Slow:", "Installing databases, Node.js, and Nginx by hand takes time and causes typos."),
            ("Configuration Drift:", "Unrecorded tweaks make servers behave differently across machines."),
            ("Hardcoded IP Errors:", "Copying container IPs manually into .env files breaks whenever containers restart."),
            ("Repeatable & Safe:", "Automation lets us destroy and rebuild the exact same LMS in minutes."),
        ],
    )

    s3 = prs.slides.add_slide(blank)
    add_header(s3, "Why These Technologies?", "Choosing the right tool for each layer without unnecessary complexity", 3)
    add_card(
        s3, 0.6, 1.55, 5.9, 5.4, "Infrastructure & DevOps Tools",
        [
            ("Docker Desktop:", "Runs isolated Linux containers on Windows—no heavy VirtualBox VMs or WSL needed."),
            ("Terraform:", "Creates networks, volumes, and containers declaratively and tracks state."),
            ("Ansible:", "Configures OS baselines, databases, and apps over Docker—no SSH keys required."),
            ("Why Only 2 DevOps Tools:", "Ansible handles OS hardening too, so Terraform + Ansible gives zero overlap."),
        ],
    )
    add_card(
        s3, 6.8, 1.55, 5.9, 5.4, "Application & Database Stack",
        [
            ("Next.js 14 (React):", "Provides a fast, clean dashboard UI and built-in REST API routes (/api/*)."),
            ("PostgreSQL 14:", "Reliable SQL database storing courses, students, enrollments, and module progress."),
            ("Nginx Reverse Proxy:", "Routes external browser traffic (:8081) cleanly to Next.js (:3000)."),
            ("edustack-control:", "Packages Terraform + Ansible inside Docker so anyone can run it on Windows."),
        ],
    )

    s4 = prs.slides.add_slide(blank)
    add_header(s4, "What Terraform & Ansible Do in EduStack", "Clear separation: Terraform builds the containers; Ansible configures inside them", 4)
    add_card(
        s4, 0.6, 1.55, 5.9, 5.4, "Terraform (Outside the Containers)",
        [
            ("Private Network:", "Creates isolated Docker bridge network edustack-net (172.28.0.0/16)."),
            ("Persistent Storage:", "Creates volume edustack_pgdata so database data survives restarts."),
            ("Container Provisioning:", "Starts edustack-db and edustack-web with port 80 -> 8081 mapping."),
            ("Dynamic Handoff:", "Auto-generates ansible/inventory.ini with live container IPs (no hardcoding)."),
        ],
        title_color=ACCENT,
    )
    add_card(
        s4, 6.8, 1.55, 5.9, 5.4, "Ansible (Inside the Containers)",
        [
            ("1. baseline Role:", "Creates lmsadmin user, sets /etc/motd banner, and installs curl/net-tools."),
            ("2. database Role:", "Installs PostgreSQL 14, creates edustack_lms DB, and seeds starter courses."),
            ("3. lms_app Role:", "Installs Node.js 20 + Nginx, writes .env.local with DB IP, and builds Next.js."),
            ("Idempotent Runs:", "Re-running Ansible checks state first and makes 0 changes if already healthy."),
        ],
        title_color=GREEN,
    )

    s5 = prs.slides.add_slide(blank)
    add_header(s5, "System Architecture", "Isolated Docker bridge network connecting Next.js web tier and PostgreSQL tier", 5)
    s5.shapes.add_picture(os.path.join(DIAGRAMS_DIR, "system_architecture.jpg"), Inches(0.5), Inches(1.45), width=Inches(8.2))
    add_card(
        s5, 8.95, 1.45, 3.9, 5.5, "How It Connects",
        [
            ("1. .\\run.bat:", "Launches edustack-control container on Windows."),
            ("2. edustack-net:", "Private bridge network isolating web and DB traffic."),
            ("3. edustack-web:", "Nginx (:8081) proxies requests to Next.js (:3000)."),
            ("4. edustack-db:", "PostgreSQL (:5432) stores data in edustack_pgdata."),
        ],
    )

    s6 = prs.slides.add_slide(blank)
    add_header(s6, "Automated Deployment Pipeline", "Sequential 5-stage workflow triggered by one command (.\\run.bat)", 6)
    s6.shapes.add_picture(os.path.join(DIAGRAMS_DIR, "deployment_pipeline.jpg"), Inches(0.6), Inches(1.5), width=Inches(12.1))
    add_card(
        s6, 0.6, 5.15, 12.1, 1.95, "Why This Flow Works",
        [
            ("No Manual Steps:", "Each stage passes its output (like container IPs in inventory.ini) directly to the next stage."),
            ("Zero Host Setup:", "Docker Desktop is the only requirement—Terraform and Ansible run inside edustack-control."),
            ("Easy Cleanup:", "Running .\\destroy.ps1 removes all containers and networks cleanly."),
        ],
    )

    s7 = prs.slides.add_slide(blank)
    add_header(s7, "Live LMS UI & Admin Telemetry", "Interactive Student/Instructor/Admin dashboard at http://localhost:8081", 7)
    s7.shapes.add_picture(os.path.join(SCREENSHOTS_DIR, "01_student_dashboard.png"), Inches(0.55), Inches(1.45), width=Inches(5.95))
    s7.shapes.add_picture(os.path.join(SCREENSHOTS_DIR, "05_admin_telemetry.png"), Inches(6.8), Inches(1.45), width=Inches(5.95))
    add_card(
        s7, 0.55, 5.15, 12.2, 1.95, "Key UI Features Verified in Browser",
        [
            ("Role Switcher:", "Switch between Student, Instructor, and Admin views in one click."),
            ("Full DB Persistence:", "Search/filter courses, toggle module checkboxes, enroll students, and add new courses."),
            ("Admin Telemetry:", "Displays live container hostname (edustack-web), Docker IP, /etc/motd status, and DB health."),
        ],
    )

    s8 = prs.slides.add_slide(blank)
    add_header(s8, "Testing, Chaos Verification & Conclusion", "Proven idempotency (changed=0) and real-time database outage detection", 8)
    add_card(
        s8, 0.55, 1.45, 5.85, 4.35, "Verified Results & Takeaways",
        [
            ("One-Command Deploy:", ".\\run.bat / deploy.ps1 completed with 0 errors."),
            ("Ansible Idempotency:", "2nd run reported changed=0, failed=0 on all nodes."),
            ("Chaos Test:", "Stopping PostgreSQL -> /api/health returns HTTP 503."),
            ("Auto-Recovery:", "Restarting PostgreSQL restores HTTP 200 & data."),
            ("Future Scope:", "Swap Docker for AWS provider & add Nagios/CI alerts."),
        ],
    )
    s8.shapes.add_picture(os.path.join(SCREENSHOTS_DIR, "08_db_chaos_degraded.png"), Inches(6.65), Inches(1.45), width=Inches(6.1))
    cap = s8.shapes.add_textbox(Inches(6.65), Inches(5.3), Inches(6.1), Inches(0.5))
    cp = cap.text_frame.paragraphs[0]
    cp.alignment = PP_ALIGN.CENTER
    cr = add_run_text(cp, "Live Chaos Test: UI detects PostgreSQL outage ('DB: Unavailable')")
    cr.font.name = "Calibri"
    cr.font.size = Pt(12)
    cr.font.italic = True
    cr.font.color.rgb = TEXT_MUTED

    thanks = s8.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.55), Inches(6.05), Inches(12.2), Inches(0.95))
    thanks.fill.solid()
    thanks.fill.fore_color.rgb = NAVY
    thanks.line.fill.background()
    tp = thanks.text_frame.paragraphs[0]
    tp.alignment = PP_ALIGN.CENTER
    tr = add_run_text(tp, "Thank You!   |   Run: .\\run.bat   |   LMS: http://localhost:8081")
    tr.font.name = "Calibri"
    tr.font.size = Pt(22)
    tr.font.bold = True
    tr.font.color.rgb = WHITE

    prs.save(OUTPUT_PATH)
    print(f"Generated: {OUTPUT_PATH} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    build_presentation()
