# Unit 5: Introduction to Ansible

Explored agentless configuration management with Ansible over SSH. Compared traditional shell scripting against idempotent Ansible tasks, created static inventory files, and connected Ansible to Vagrant VMs.

## What Was Done
- Compared imperative shell scripts (`setup_nginx.sh`) with declarative Ansible tasks
- Created `hosts.ini` with host groups and SSH connection variables
- Provisioned local test nodes with Vagrant and verified connectivity using `ansible all -m ping`
- Ran basic setup tasks with `ping_test.yml`
