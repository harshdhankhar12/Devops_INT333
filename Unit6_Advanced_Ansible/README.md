# Unit 6: Advanced Ansible

Structured Ansible automation using roles, handlers, variables, prompts, tags, and error-handling blocks. Automated application deployment on AWS EC2 instances using `ansible-playbook`.

## What Was Done
- Organized tasks and handlers into a reusable `webapp` role
- Used `vars_prompt`, `ansible_facts`, `environment`, `tags`, and `block/rescue` in `site.yml`
- Triggered service reloads cleanly with handlers
- Created `aws_deploy.yml` to deploy and configure the application on AWS EC2 hosts
