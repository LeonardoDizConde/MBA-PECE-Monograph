# syntax=thesis-toolkit/tools/docker/dockerfile:1.7
#
# Imagem de ferramentas da monografia (TeX Live, Ghostscript, pytest, PyMuPDF), sem privilégios.
# Uso, segurança, variáveis e limites: thesis-toolkit/tools/docker/README.md. Estágios: venv e runtime.
# A imagem do TeX Live deve ser a mesma de thesis-toolkit/tools/scripts/tools.env (TEXLIVE_IMAGE).

ARG TEXLIVE_IMAGE=texlive/texlive:latest@sha256:a7ae4dfa9d521b5db14446872fa488b839021d1f604d0a3c74461784895f2a67

# ---------------------------------------------------------------------------- venv
FROM ${TEXLIVE_IMAGE} AS venv

RUN apt-get update \
    && apt-get install -y --no-install-recommends python3-venv python3-pip \
    && rm -rf /var/lib/apt/lists/*

COPY thesis-toolkit/tools/scripts/python/requirements-test.txt /tmp/requirements-test.txt
RUN --mount=type=cache,target=/root/.cache/pip \
    python3 -m venv /opt/venv \
    && /opt/venv/bin/pip install --requirement /tmp/requirements-test.txt

# --------------------------------------------------------------------------- runtime
FROM ${TEXLIVE_IMAGE} AS runtime

LABEL org.opencontainers.image.title="thesis-tools" \
      org.opencontainers.image.description="TeX Live, Ghostscript e testes ABNT para compilar a monografia" \
      org.opencontainers.image.base.name="${TEXLIVE_IMAGE}"

# Usuário sem privilégios (UID e GID: thesis-toolkit/tools/docker/README.md).
ARG USER_UID=1000
ARG USER_GID=1000
RUN (getent group "${USER_GID}" >/dev/null || groupadd --gid "${USER_GID}" monograph) \
    && useradd --create-home --uid "${USER_UID}" --gid "${USER_GID}" --shell /bin/sh monograph

COPY --from=venv /opt/venv /opt/venv

# Modo nativo no container; HOME em /tmp (tmpfs) porque a raiz é somente leitura.
ENV PATH="/opt/venv/bin:${PATH}" \
    DEV_RUNNER=native \
    HOME=/tmp \
    PYTHONDONTWRITEBYTECODE=1

USER monograph
WORKDIR /work

# O repositório é montado em /work; o comando é qualquer um de thesis-toolkit/tools/scripts/shell/dev.sh.
ENTRYPOINT ["sh", "/work/thesis-toolkit/tools/scripts/shell/dev.sh"]
CMD ["build:main"]
