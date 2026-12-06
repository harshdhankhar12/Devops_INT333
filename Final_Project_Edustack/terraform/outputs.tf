output "network_name" {
  value = docker_network.edustack_net.name
}

output "db_container_ip" {
  value = one(docker_container.edustack_db.network_data).ip_address
}

output "web_container_ip" {
  value = one(docker_container.edustack_web.network_data).ip_address
}

output "lms_url" {
  value = "http://localhost:${var.web_host_port}"
}
