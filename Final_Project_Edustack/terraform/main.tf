resource "docker_network" "edustack_net" {
  name   = "edustack-net"
  driver = "bridge"

  ipam_config {
    subnet  = var.subnet_cidr
    gateway = "172.28.0.1"
  }
}

resource "docker_volume" "pgdata" {
  name = "edustack_pgdata"
}

data "docker_image" "base_node" {
  name = var.base_image_name
}

resource "docker_container" "edustack_db" {
  name     = "edustack-db"
  hostname = "edustack-db"
  image    = data.docker_image.base_node.id
  restart  = "unless-stopped"

  networks_advanced {
    name = docker_network.edustack_net.name
  }

  volumes {
    volume_name    = docker_volume.pgdata.name
    container_path = "/var/lib/postgresql"
  }
}

resource "docker_container" "edustack_web" {
  name     = "edustack-web"
  hostname = "edustack-web"
  image    = data.docker_image.base_node.id
  restart  = "unless-stopped"

  networks_advanced {
    name = docker_network.edustack_net.name
  }

  ports {
    internal = 80
    external = var.web_host_port
  }
}

resource "local_file" "ansible_inventory" {
  filename = "${path.module}/../ansible/inventory.ini"
  content = templatefile("${path.module}/templates/inventory.ini.tftpl", {
    db_name  = docker_container.edustack_db.name
    db_ip    = one(docker_container.edustack_db.network_data).ip_address
    web_name = docker_container.edustack_web.name
    web_ip   = one(docker_container.edustack_web.network_data).ip_address
  })
}
