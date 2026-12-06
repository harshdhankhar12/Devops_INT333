CREATE TABLE IF NOT EXISTS courses (
  id SERIAL PRIMARY KEY,
  code VARCHAR(32) UNIQUE NOT NULL,
  title VARCHAR(255) NOT NULL,
  instructor VARCHAR(255) NOT NULL,
  category VARCHAR(100) NOT NULL,
  description TEXT NOT NULL DEFAULT ''
);

CREATE TABLE IF NOT EXISTS students (
  id SERIAL PRIMARY KEY,
  name VARCHAR(255) NOT NULL,
  email VARCHAR(255) UNIQUE NOT NULL
);

CREATE TABLE IF NOT EXISTS enrollments (
  id SERIAL PRIMARY KEY,
  student_id INTEGER NOT NULL REFERENCES students(id) ON DELETE CASCADE,
  course_id INTEGER NOT NULL REFERENCES courses(id) ON DELETE CASCADE,
  enrolled_at TIMESTAMP NOT NULL DEFAULT NOW(),
  UNIQUE(student_id, course_id)
);

CREATE TABLE IF NOT EXISTS lessons (
  id SERIAL PRIMARY KEY,
  course_id INTEGER NOT NULL REFERENCES courses(id) ON DELETE CASCADE,
  title VARCHAR(255) NOT NULL,
  completed BOOLEAN NOT NULL DEFAULT FALSE
);

INSERT INTO courses (code, title, instructor, category, description)
VALUES
  ('INT333', 'DevOps Advance Configuration Management', 'Manpreet Kaur', 'DevOps', 'Infrastructure provisioning with Terraform and configuration orchestration with Ansible.'),
  ('INT334', 'Containerized Cloud Architecture', 'Dr. Arjun Mehta', 'Cloud', 'Designing isolated multi-tier Docker networks, volumes, and reverse proxies.'),
  ('CSE402', 'Database Systems & PostgreSQL', 'Prof. Neha Sharma', 'Databases', 'Relational schema modeling, indexing, and high-availability database operations.')
ON CONFLICT (code) DO NOTHING;

INSERT INTO students (name, email)
VALUES
  ('Harsh', 'harsh@edustack.local'),
  ('Aarav Singh', 'aarav@edustack.local'),
  ('Priya Verma', 'priya@edustack.local')
ON CONFLICT (email) DO NOTHING;

INSERT INTO enrollments (student_id, course_id)
SELECT s.id, c.id FROM students s, courses c
WHERE (s.email = 'harsh@edustack.local' AND c.code IN ('INT333', 'INT334'))
   OR (s.email = 'aarav@edustack.local' AND c.code = 'INT333')
   OR (s.email = 'priya@edustack.local' AND c.code = 'CSE402')
ON CONFLICT (student_id, course_id) DO NOTHING;

INSERT INTO lessons (course_id, title, completed)
SELECT c.id, v.title, v.completed
FROM courses c
JOIN (
  VALUES
    ('INT333', 'Module 1: Terraform Docker Provider & Networks', TRUE),
    ('INT333', 'Module 2: Dynamic Inventory Generation', TRUE),
    ('INT333', 'Module 3: Idempotent Ansible Playbooks', FALSE),
    ('INT334', 'Module 1: Bridge Networking & Port Mapping', TRUE),
    ('INT334', 'Module 2: Nginx Reverse Proxy Setup', FALSE),
    ('CSE402', 'Module 1: PostgreSQL Roles & pg_hba.conf', TRUE),
    ('CSE402', 'Module 2: Connection Pooling in Next.js', FALSE)
) AS v(code, title, completed) ON c.code = v.code
WHERE NOT EXISTS (SELECT 1 FROM lessons l WHERE l.course_id = c.id);
