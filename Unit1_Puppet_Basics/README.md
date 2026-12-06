# Unit 1: Puppet Basics

Practiced pull-based configuration management using Puppet. Set up an isolated local node with Vagrant, wrote basic manifests for packages, files, and users, and used ERB templates with Facter facts to generate dynamic system files.

## What Was Done
- Compared push vs pull configuration models
- Installed Puppet agent and inspected system facts using `facter`
- Created `site.pp` to manage `nginx`, `motd`, and a local service user
- Built `motd.erb` using Facter variables
- Tested manifests locally in isolation using Vagrant and `puppet apply`
