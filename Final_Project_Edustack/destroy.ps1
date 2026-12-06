$ErrorActionPreference = "Stop"

$Root = $PSScriptRoot
$Pipeline = @'
set -euo pipefail
cd /workspace/terraform
if [ -f terraform.tfstate ]; then
  terraform destroy -auto-approve -input=false
fi
rm -f /workspace/ansible/inventory.ini
'@ -replace "`r`n", "`n"

docker run --rm `
  -v /var/run/docker.sock:/var/run/docker.sock `
  -v "${Root}:/workspace" `
  edustack-control:latest `
  bash -c $Pipeline

Write-Host "EduStack environment destroyed." -ForegroundColor Yellow
