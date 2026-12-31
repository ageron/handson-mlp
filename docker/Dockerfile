FROM debian:trixie-slim

WORKDIR /content

COPY ./pyproject.toml ./
COPY ./uv.lock ./
COPY ./.python-version ./
COPY ./apt.txt ./

ENV VIRTUAL_ENV=/opt/venvs/handson-mlp
ENV UV_PATH=/root/.local/bin
ENV PATH="$UV_PATH:$VIRTUAL_ENV/bin:$PATH"

# Choose the PyTorch variants, such as cpu or cu126
# See the list at https://pytorch.org/get-started/locally/ (select Linux)
ARG PT_VARIANT=cpu
ENV PT_VARIANT=${PT_VARIANT}

# The library versions come from uv.lock, except for the CUDA libraries: these
# are skipped, so that uv can pick the ones that match PT_VARIANT (if any).
# Box2D has no Linux arm64 wheels, so on arm64 we build box2d-py instead.
RUN apt-get update && \
    xargs -a apt.txt apt-get install -y --no-install-recommends && \
    curl -LsSf https://astral.sh/uv/install.sh | sh && \
    uv venv $VIRTUAL_ENV && \
    ARCH=$(dpkg --print-architecture) && \
    if [ "$ARCH" = "amd64" ]; then EXTRA="--extra box2d"; fi && \
    uv export --frozen --no-dev --no-hashes --no-emit-project $EXTRA \
        --quiet --output-file /tmp/locked.txt && \
    grep -vE '^(nvidia-|triton)' /tmp/locked.txt > /tmp/requirements.txt && \
    uv pip install --torch-backend "$PT_VARIANT" -r /tmp/requirements.txt && \
    if [ "$ARCH" != "amd64" ]; then \
        uv pip install swig && \
        uv pip install box2d-py && \
        uv pip uninstall swig; \
    fi && \
    apt-get purge -y build-essential cmake && \
    apt-get autoremove -y && \
    uv cache clean && \
    rm -rf /tmp/*.txt /var/lib/apt/lists/* && \
    echo 'Success'

EXPOSE 8888

CMD ["jupyter", "lab", "--ip=0.0.0.0", "--port=8888", "--no-browser", "--allow-root"]
