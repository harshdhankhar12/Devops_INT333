variable "ami_id" {
  type = string
}

variable "instance_type" {
  type = string
}

variable "security_group_id" {
  type = string
}

variable "env_name" {
  type = string
}

resource "aws_instance" "app" {
  ami                    = var.ami_id
  instance_type          = var.instance_type
  vpc_security_group_ids = [var.security_group_id]

  tags = {
    Name = "${var.env_name}-web-server"
  }
}

output "public_ip" {
  value = aws_instance.app.public_ip
}
