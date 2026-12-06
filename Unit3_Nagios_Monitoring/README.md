# Unit 3: Nagios Monitoring

Set up Nagios Core to monitor a web server and a deployed sample application. Configured host definitions, service checks, thresholds for soft/hard states, and verified alerts through the Nagios web interface.

## What Was Done
- Installed Nagios prerequisites, Apache, and Nagios plugins
- Configured `webserver.cfg` to monitor HTTP, SSH, CPU load, and disk usage
- Added custom check commands in `commands.cfg`
- Deployed a simple web application with `app_deploy.sh` and verified live status, downtimes, and host comments in the Nagios dashboard
