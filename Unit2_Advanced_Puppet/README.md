# Unit 2: Advanced Puppet

Built reusable Puppet modules with classes, defined resource types, and custom Ruby functions. Configured a web server cluster behind a load balancer and applied manifests directly from the command line.

## What Was Done
- Structured a custom `webserver` module with `init.pp` and `vhost.pp`
- Managed packages, config files, and service restarts using `notify` and `subscribe`
- Wrote a custom parser function `format_port` to normalize port strings
- Configured an Nginx upstream load balancer manifest across two backend nodes
- Executed and verified manifests with `puppet apply --noop` and `puppet apply`
