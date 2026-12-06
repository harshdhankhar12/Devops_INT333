FROM ubuntu:22.04

ENV DEBIAN_FRONTEND=noninteractive

RUN sed -i -E 's|http://(archive\|security)\.ubuntu\.com/ubuntu|http://azure.archive.ubuntu.com/ubuntu|g' /etc/apt/sources.list && \
    apt-get update && \
    apt-get install -y --no-install-recommends \
      python3 \
      python3-apt \
      sudo \
      iputils-ping \
      ca-certificates \
      curl && \
    rm -rf /var/lib/apt/lists/*

CMD ["sleep", "infinity"]
