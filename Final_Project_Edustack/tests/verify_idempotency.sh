#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

OUTPUT=$(docker run --rm \
  -v /var/run/docker.sock:/var/run/docker.sock \
  -v "${ROOT_DIR}:/workspace" \
  edustack-control:latest \
  bash -c 'cd /workspace/ansible && export ANSIBLE_CONFIG=/workspace/ansible/ansible.cfg && ansible-playbook -i inventory.ini site.yml')

echo "$OUTPUT"

if echo "$OUTPUT" | grep -E "changed=[1-9]|failed=[1-9]|unreachable=[1-9]" >/dev/null; then
  echo "IDEMPOTENCY CHECK FAILED"
  exit 1
fi

echo "IDEMPOTENCY CHECK PASSED (changed=0, failed=0)"
