$lb_config = @(END)
upstream backend_cluster {
  server 192.168.56.11:8080;
  server 192.168.56.12:8080;
}

server {
  listen 80;
  location / {
    proxy_pass http://backend_cluster;
  }
}
END

package { 'nginx':
  ensure => installed,
}

file { '/etc/nginx/conf.d/loadbalancer.conf':
  ensure  => file,
  content => $lb_config,
  require => Package['nginx'],
  notify  => Service['nginx'],
}

service { 'nginx':
  ensure => running,
  enable => true,
}
