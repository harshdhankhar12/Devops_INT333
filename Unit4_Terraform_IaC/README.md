# Unit 4: Infrastructure as Code with Terraform

Provisioned cloud infrastructure on AWS using Terraform. Worked with resource dependencies, state files, reusable modules, and workspaces for environment separation.

## What Was Done
- Initialized providers and ran `terraform plan` and `terraform apply` workflows
- Created security groups and EC2 instances with explicit and implicit dependencies
- Separated reusable compute logic into `modules/web_server`
- Tested `dev` and `prod` isolation using `terraform workspace`
- Exposed instance IP through `outputs.tf` for downstream Ansible inventory usage
