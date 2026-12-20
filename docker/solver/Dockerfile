# syntax=docker/dockerfile:1.7
FROM python:3.12-slim-bookworm AS solver-base

ENV DEBIAN_FRONTEND=noninteractive \
    PIP_NO_CACHE_DIR=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    TERM=xterm

# Core solver image: enough for artifacts, web/crypto/reverse/pwn/forensics,
# trusted analyzer sandboxing, and offline playbook smoke tests. Heavy optional
# toolchains live in profile stages below so the default image stays compact.
RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        binutils file xxd grep coreutils \
        libc6 libstdc++6 gdb gdbserver \
        gcc g++ make libc6-dev libssl-dev libffi-dev zlib1g-dev \
        git curl wget netcat-openbsd nmap \
        unzip zip jq patchelf \
        steghide libimage-exiftool-perl binwalk tshark foremost sleuthkit \
        zbar-tools poppler-utils \
        ruby ruby-dev libseccomp-dev php-cli \
        john hashcat pocl-opencl-icd \
        ffmpeg sox socat pngcheck yara wabt libsndfile1 \
        nodejs npm \
        bc flex bison libelf-dev regripper libgomp1 libicu72 \
        tesseract-ocr tesseract-ocr-eng tesseract-ocr-khm \
        7zip whois dnsutils \
        cryptsetup-bin dislocker libbde-utils libfvde-utils libluksde-utils \
        adb libmhash2 libmcrypt4 libjpeg62-turbo \
        libgmp-dev libpcap-dev libbz2-dev liblzma-dev libcrypto++-dev \
    && rm -rf /var/lib/apt/lists/*

# Core Python CTF stack. Keep protobuf in the same install (no later upgrade
# layer) and omit packages owned by optional profile stages to avoid churn.
RUN pip install --no-cache-dir --upgrade pip \
    && pip install --no-cache-dir \
        pwntools \
        z3-solver \
        pycryptodome \
        requests \
        beautifulsoup4 \
        lxml \
        scapy \
        capstone \
        ropper \
        sympy \
        pyjwt \
        angr \
        volatility3 \
        fpylll \
        cysignals \
        numpy \
        pillow \
        python-evtx \
        itsdangerous \
        flask \
        flask-unsign \
        msoffcrypto-tool \
        olefile \
        h3 \
        argon2-cffi \
        'protobuf>=7.35.1' \
        aiohttp \
        pypykatz \
        dissect \
        regipy \
        python-registry \
        pefile \
        dnfile \
        yara-python \
        flare-capa

# Document/Office/PDF helpers and light forensics libraries shared by the
# default and all profile images.
RUN pip install --no-cache-dir \
        pypdf \
        pylnk3 \
        oletools \
        openpyxl \
        python-docx \
        pikepdf \
        mutagen \
        soundfile \
        wasmtime \
        impacket \
        certipy-ad \
        google-auth \
        pytesseract \
        py7zr

# Rizin static release, trimmed to the 4 commonly used binaries with debug
# symbols stripped, no static archives, and no sigdb database (was ~770 MB).
RUN mkdir -p /opt/rizin \
    && curl -fsSL -o /tmp/rizin.tar.xz https://github.com/rizinorg/rizin/releases/download/v0.9.1/rizin-v0.9.1-static-x86_64.tar.xz \
    && echo "9102249a9f0b6319c5334a2e5cf8d9cc3f2035e1d3def027c41f6a90f647e8cf  /tmp/rizin.tar.xz" | sha256sum -c - \
    && python3 -c "import lzma,shutil; shutil.copyfileobj(lzma.open('/tmp/rizin.tar.xz'), open('/tmp/rizin.tar','wb'))" \
    && tar -xf /tmp/rizin.tar -C /opt/rizin \
    && rm -f /tmp/rizin.tar.xz /tmp/rizin.tar \
    && rm -rf /opt/rizin/lib /opt/rizin/share/rizin/sigdb \
    && find /opt/rizin/bin -type f \
         ! -name rizin ! -name rz-bin ! -name rz-asm ! -name rz-ax -delete \
    && for bin in rizin rz-bin rz-asm rz-ax; do \
         [ -f "/opt/rizin/bin/$bin" ] && strip --strip-all "/opt/rizin/bin/$bin" || true; \
         ln -sf "/opt/rizin/bin/$bin" "/usr/local/bin/$bin"; \
       done \
    && printf '#!/bin/sh\nexec /opt/rizin/bin/rizin "$@"\n' > /usr/local/bin/radare2 \
    && cp /usr/local/bin/radare2 /usr/local/bin/r2 \
    && chmod +x /usr/local/bin/radare2 /usr/local/bin/r2

# 7zip + stegseek from pinned artifacts.
RUN ln -sf /usr/bin/7zz /usr/local/bin/7z \
    && curl -fsSL -o /tmp/stegseek.deb https://github.com/RickdeJager/stegseek/releases/download/v0.6/stegseek_0.6-1.deb \
    && echo "7218c0e0d0cc81e31678eac6d63d1af46eccd6a0d4a9299e3b68b11e7bfc92f3  /tmp/stegseek.deb" | sha256sum -c - \
    && dpkg -i /tmp/stegseek.deb \
    && rm -f /tmp/stegseek.deb \
    && gem install one_gadget -v 1.10.0 --no-document \
    && gem install seccomp-tools -v 1.6.0 --no-document \
    && gem install zsteg --no-document

# Jumbo John (the Debian package is core John without 2john helpers / --pot=).
RUN mkdir -p /tmp/john \
    && curl -fsSL -o /tmp/john/src.tar.gz https://github.com/openwall/john/archive/0ec9c550f2e443d200e31ee00134af332e40e733.tar.gz \
    && echo "abc06db1850ed5d659e2314d2f9d2587e337be48ea5f196d19e2949a2fc6126c  /tmp/john/src.tar.gz" | sha256sum -c - \
    && tar -xzf /tmp/john/src.tar.gz -C /tmp/john --strip-components=1 \
    && cd /tmp/john/src \
    && ./configure --disable-opencl \
    && make -sj"$(nproc)" \
    && mkdir -p /opt/john/run \
    && cp -a /tmp/john/run/. /opt/john/run/ \
    && printf '#!/bin/sh\nexport JOHN=/opt/john/run\nexec /opt/john/run/john "$@"\n' > /usr/local/bin/john \
    && chmod +x /usr/local/bin/john \
    && for helper in /opt/john/run/*2john*; do \
        [ -e "$helper" ] || continue; \
        base="$(basename "$helper")"; \
        ln -sf "$helper" "/usr/local/bin/$base"; \
        case "$base" in *.py|*.pl) ln -sf "$helper" "/usr/local/bin/${base%.*}";; esac; \
    done \
    && rm -rf /tmp/john

RUN git clone --depth 1 https://github.com/mandiant/capa-rules /opt/capa-rules \
    && printf '#!/bin/sh\nexec pwn checksec "$@"\n' > /usr/local/bin/checksec \
    && chmod +x /usr/local/bin/checksec \
    && ln -sf /usr/local/bin/vol /usr/local/bin/volatility3 \
    && ln -sf /usr/local/bin/vol /usr/local/bin/vol.py

COPY office2john.py /usr/local/bin/office2john.py
ENV JOHN=/opt/john/run
WORKDIR /work

# ---------------------------------------------------------------------------
# Optional profile stages. Build with:
#   docker build --target solver-blockchain -t ctf-hunter-solver:blockchain docker/solver
# or use docker/solver/build.sh <profile>...
# ---------------------------------------------------------------------------

# .NET SDK is only needed in a builder stage; the mobile profile keeps only the
# ILSpy tool plus the lightweight .NET runtime.
FROM solver-base AS dotnet-builder
RUN curl -fsSL https://dot.net/v1/dotnet-install.sh -o /tmp/dotnet-install.sh \
    && bash /tmp/dotnet-install.sh --channel 8.0 --install-dir /usr/share/dotnet \
    && ln -sf /usr/share/dotnet/dotnet /usr/local/bin/dotnet \
    && DOTNET_CLI_TELEMETRY_OPTOUT=1 DOTNET_NOLOGO=1 \
        dotnet tool install --tool-path /opt/ilspy ilspycmd --version 9.1.0.7988 \
    && rm -f /tmp/dotnet-install.sh

# Mobile/.NET profile: Java/JADX, .NET/ILSpy, Mono, and Frida.
FROM solver-base AS solver-mobile
RUN apt-get update \
    && apt-get install -y --no-install-recommends default-jdk-headless mono-devel libicu72 \
    && rm -rf /var/lib/apt/lists/*
RUN curl -fsSL https://dot.net/v1/dotnet-install.sh -o /tmp/dotnet-install.sh \
    && bash /tmp/dotnet-install.sh --runtime dotnet --channel 8.0 --install-dir /usr/share/dotnet \
    && ln -sf /usr/share/dotnet/dotnet /usr/local/bin/dotnet \
    && rm -f /tmp/dotnet-install.sh
COPY --from=dotnet-builder /opt/ilspy /opt/ilspy
RUN ln -sf /opt/ilspy/ilspycmd /usr/local/bin/ilspycmd \
    && mkdir -p /opt/jadx \
    && curl -fsSL -o /tmp/jadx.zip https://github.com/skylot/jadx/releases/download/v1.5.7/jadx-1.5.7.zip \
    && echo "1755e4242ade71a077438723689f404079592ec7764a3a0572f98fef94ebcbf3  /tmp/jadx.zip" | sha256sum -c - \
    && unzip -q /tmp/jadx.zip -d /opt/jadx \
    && ln -sf /opt/jadx/bin/jadx /usr/local/bin/jadx \
    && rm -f /tmp/jadx.zip \
    && pip install --no-cache-dir frida-tools

# Blockchain/Web3 profile: Foundry, web3.py, py-solc-x + cached solc builds.
FROM solver-base AS solver-blockchain
ENV SOLCX_BINARY_PATH=/opt/solcx
RUN mkdir -p /opt/solcx /opt/foundry \
    && curl -fsSL -o /tmp/foundry.tar.gz https://github.com/foundry-rs/foundry/releases/download/v1.10.1/foundry_v1.10.1_linux_amd64.tar.gz \
    && echo "577ba5548f74748c7e75bd324a98084b8812b1a34001b5c9527c832975ad06bc  /tmp/foundry.tar.gz" | sha256sum -c - \
    && tar -xzf /tmp/foundry.tar.gz -C /opt/foundry \
    && for b in forge cast anvil chisel solar; do ln -sf /opt/foundry/$b /usr/local/bin/$b; done \
    && rm -f /tmp/foundry.tar.gz \
    && pip install --no-cache-dir web3 eth-account py-solc-x \
    && python3 - <<'PY'
import solcx
for version in ("0.4.26", "0.5.17", "0.6.12", "0.7.6", "0.8.26"):
    solcx.install_solc(version)
    print("solc", version, "cached")
print("installed", [str(item) for item in solcx.get_installed_solc_versions()])
PY

# Audio/ASR profile: faster-whisper + ffmpeg (already in base). Model weights
# are NOT baked into the image; mount them at /opt/whisper (see README) or run
# `fetch-whisper-models` inside this profile.
FROM solver-base AS solver-audio
RUN pip install --no-cache-dir faster-whisper 'av==15.1.0' huggingface_hub
COPY whisper_transcribe.py /usr/local/bin/whisper-transcribe
COPY fetch_whisper_models.py /usr/local/bin/fetch-whisper-models
RUN chmod +x /usr/local/bin/whisper-transcribe /usr/local/bin/fetch-whisper-models

# Forensics/image profile: OpenCV, SciPy, and matplotlib (OpenCV/lib deps were
# the bulk of the previous document layer).
FROM solver-base AS solver-forensics
RUN pip install --no-cache-dir opencv-python-headless scipy matplotlib

# SageMath + QEMU profile: kept out of the default image because SageMath and
# system QEMU account for ~3 GB of dependencies.
FROM solver-base AS solver-sage
RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        sagemath qemu-system-x86 qemu-system-arm qemu-system-misc qemu-user cpio \
    && rm -rf /var/lib/apt/lists/*

# Compatibility union image: all optional toolchains (models still mounted).
FROM solver-mobile AS solver-full
ENV SOLCX_BINARY_PATH=/opt/solcx
RUN mkdir -p /opt/solcx /opt/foundry \
    && curl -fsSL -o /tmp/foundry.tar.gz https://github.com/foundry-rs/foundry/releases/download/v1.10.1/foundry_v1.10.1_linux_amd64.tar.gz \
    && echo "577ba5548f74748c7e75bd324a98084b8812b1a34001b5c9527c832975ad06bc  /tmp/foundry.tar.gz" | sha256sum -c - \
    && tar -xzf /tmp/foundry.tar.gz -C /opt/foundry \
    && for b in forge cast anvil chisel solar; do ln -sf /opt/foundry/$b /usr/local/bin/$b; done \
    && rm -f /tmp/foundry.tar.gz \
    && pip install --no-cache-dir web3 eth-account py-solc-x \
    && python3 - <<'PY'
import solcx
for version in ("0.4.26", "0.5.17", "0.6.12", "0.7.6", "0.8.26"):
    solcx.install_solc(version)
    print("solc", version, "cached")
print("installed", [str(item) for item in solcx.get_installed_solc_versions()])
PY
RUN pip install --no-cache-dir faster-whisper 'av==15.1.0' huggingface_hub opencv-python-headless scipy matplotlib
COPY whisper_transcribe.py /usr/local/bin/whisper-transcribe
COPY fetch_whisper_models.py /usr/local/bin/fetch-whisper-models
RUN chmod +x /usr/local/bin/whisper-transcribe /usr/local/bin/fetch-whisper-models
RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        sagemath qemu-system-x86 qemu-system-arm qemu-system-misc qemu-user cpio \
    && rm -rf /var/lib/apt/lists/*

# Default build target: the compact base solver image. Profile targets must be
# requested explicitly with --target solver-<profile>.
FROM solver-base AS solver
