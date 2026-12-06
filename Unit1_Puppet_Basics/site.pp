package { 'nginx':
  ensure => installed,
}

user { 'deployer':
  ensure     => present,
  managehome => true,
  shell      => '/bin/bash',
}

file { '/etc/motd':
  ensure  => file,
  content => template('motd.erb'),
  mode    => '0644',
}

service { 'nginx':
  ensure  => running,
  enable  => true,
  require => Package['nginx'],
}
