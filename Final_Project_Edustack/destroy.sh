#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

docker run --rm \
  -v /var/run/docker.sock:/var/run/docker.sock \
  -v "${ROOT_DIR}:/workspace" \
  edustack-control:latest \
  bash -c '
    set -euo pipefail
    cd /workspace/terraform
    if [ -f terraform.tfstate ]; then
      terraform destroy -auto-approve -input=false
    fi
    rm -f /workspace/ansible/inventory.ini
  '

echo "EduStack environment destroyed."
