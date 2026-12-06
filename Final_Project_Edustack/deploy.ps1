$ErrorActionPreference = "Stop"

$Root = $PSScriptRoot
if (-not (docker images -q edustack-control:latest)) {
  Get-Content -Raw "$Root\docker\control\Dockerfile" | docker build -t edustack-control:latest -
  if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
}

if (-not (docker images -q edustack-node:22.04)) {
  Get-Content -Raw "$Root\docker\ubuntu-base\Dockerfile" | docker build -t edustack-node:22.04 -
  if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
}

$Pipeline = @'
set -euo pipefail
cd /workspace/terraform
terraform init -input=false
terraform apply -auto-approve -input=false
cd /workspace/ansible
export ANSIBLE_CONFIG=/workspace/ansible/ansible.cfg
ansible-playbook -i inventory.ini site.yml
'@ -replace "`r`n", "`n"

docker run --rm `
  -v /var/run/docker.sock:/var/run/docker.sock `
  -v "${Root}:/workspace" `
  edustack-control:latest `
  bash -c $Pipeline
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

Write-Host ""
Write-Host "EduStack LMS is live at: http://localhost:8081" -ForegroundColor Green
