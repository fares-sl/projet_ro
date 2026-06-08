FROM ubuntu:24.04

RUN apt-get update && apt-get install -y \
    libc6 \
    && rm -rf /var/lib/apt/lists/*

RUN useradd -m pwn
WORKDIR /home/pwn

COPY main ./run
COPY app ./app

RUN chown -R root:root /home/pwn && \
    chmod -R 555 /home/pwn

USER pwn
EXPOSE 5000

CMD ["./run"]
