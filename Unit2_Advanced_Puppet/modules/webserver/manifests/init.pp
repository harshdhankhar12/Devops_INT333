class webserver (
  Integer $port = 80,
  String $doc_root = '/var/www/html',
) {
  package { 'nginx':
    ensure => installed,
  }

  file { $doc_root:
    ensure => directory,
    owner  => 'www-data',
    group  => 'www-data',
    mode   => '0755',
  }

  service { 'nginx':
    ensure    => running,
    enable    => true,
    subscribe => Package['nginx'],
  }
}
