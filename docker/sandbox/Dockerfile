FROM debian:trixie-slim

ENV DEBIAN_FRONTEND=noninteractive
RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        file binutils xxd grep coreutils libc6 libstdc++6 \
        python3 ca-certificates \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /work
# pwn.sandbox_smoke mounts the challenge workspace read-only and runs the
# selected ELF with --network none, --read-only, resource limits, and a
# temporary /tmp. No shell is exposed as an MCP tool.
