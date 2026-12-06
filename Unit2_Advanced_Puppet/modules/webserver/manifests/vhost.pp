define webserver::vhost (
  Integer $port = 80,
  String $server_name = $title,
  String $doc_root = "/var/www/${title}",
) {
  file { $doc_root:
    ensure => directory,
    mode   => '0755',
  }

  file { "/etc/nginx/sites-available/${title}.conf":
    ensure  => file,
    content => "server {\n  listen ${port};\n  server_name ${server_name};\n  root ${doc_root};\n}\n",
    notify  => Service['nginx'],
  }

  file { "/etc/nginx/sites-enabled/${title}.conf":
    ensure => link,
    target => "/etc/nginx/sites-available/${title}.conf",
    notify => Service['nginx'],
  }
}
