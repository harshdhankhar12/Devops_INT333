#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

docker build -t edustack-control:latest - < "${ROOT_DIR}/docker/control/Dockerfile"
docker build -t edustack-node:22.04 - < "${ROOT_DIR}/docker/ubuntu-base/Dockerfile"

docker run --rm \
  -v /var/run/docker.sock:/var/run/docker.sock \
  -v "${ROOT_DIR}:/workspace" \
  edustack-control:latest \
  bash -c '
    set -euo pipefail
    cd /workspace/terraform
    terraform init -input=false
    terraform apply -auto-approve -input=false
    cd /workspace/ansible
    export ANSIBLE_CONFIG=/workspace/ansible/ansible.cfg
    ansible-playbook -i inventory.ini site.yml
  '

echo ""
echo "EduStack LMS is live at: http://localhost:8081"
