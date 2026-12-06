module Puppet::Parser::Functions
  newfunction(:format_port, :type => :rvalue) do |args|
    port = args[0].to_i
    ":#{port}"
  end
end
