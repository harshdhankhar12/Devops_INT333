variable "subnet_cidr" {
  type    = string
  default = "172.28.0.0/16"
}

variable "web_host_port" {
  type    = number
  default = 8081
}

variable "base_image_name" {
  type    = string
  default = "edustack-node:22.04"
}
