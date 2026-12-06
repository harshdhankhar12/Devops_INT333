# EduStack — Automated LMS Platform

Multi-tier Learning Management System (LMS) built with Next.js, PostgreSQL, Docker, Terraform, and Ansible.

## Architecture

1. **Terraform (`terraform/`)**: Provisions the isolated Docker bridge network (`edustack-net`), persistent PostgreSQL volume (`edustack_pgdata`), and containers (`edustack-db`, `edustack-web`), then dynamically generates `ansible/inventory.ini`.
2. **Ansible (`ansible/`)**: Connects via `community.docker` and runs three roles:
   - `baseline`: Creates `lmsadmin` operator user, enforces `/etc/motd` compliance banner, and installs diagnostic utilities.
   - `database`: Installs PostgreSQL, configures `edustack_lms`, and seeds sample courses, students, and enrollments (`seed.sql`).
   - `lms_app`: Installs Node.js 20 LTS and Nginx, builds and runs the Next.js LMS app, and proxies port `80` (`http://localhost:8081`).

## Project Structure

- `app/` - Next.js LMS application source code and configuration
- `terraform/` - Docker infrastructure provisioning and dynamic inventory template
- `ansible/` - Configuration management roles (`baseline`, `database`, `lms_app`) and playbook
- `docker/` - Base container definitions (`control`, `ubuntu-base`)
- `tests/` - Chaos and idempotency verification scripts (`chaos_stop_db.sh`, `chaos_stop_web.sh`, `verify_idempotency.sh`)
- `docs/` - Architecture diagrams, screenshots, project report, and presentation
- `deploy.ps1` / `deploy.sh` - Full automated deployment scripts
- `destroy.ps1` / `destroy.sh` - Full infrastructure teardown scripts

## Quick Start

Ensure Docker Desktop is running.

### Windows (PowerShell)
```powershell
.\deploy.ps1
```
Teardown:
```powershell
.\destroy.ps1
```

### Linux / macOS / Git Bash
```bash
./deploy.sh
```
Teardown:
```bash
./destroy.sh
```

Open `http://localhost:8081` in your browser.
