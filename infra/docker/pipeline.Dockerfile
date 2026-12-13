# Runtime image for the pipeline (used by the Argo workflow).
# Build: docker build -f infra/docker/pipeline.Dockerfile --build-arg DEV_IMAGE=<registry>/slam-onboarding-dev:<hash> -t <registry>/slam-pipeline:<version> .
ARG DEV_IMAGE=ghcr.io/example/slam-onboarding-dev:pinned-hash
FROM ${DEV_IMAGE}

WORKDIR /opt/slam
COPY CMakeLists.txt pyproject.toml ./
COPY pipeline ./pipeline
COPY modules ./modules
RUN cmake -S . -B build -G Ninja -DCMAKE_BUILD_TYPE=Release \
    && cmake --build build --target run_pipeline eskf_run icp_register deskew_scan project_lidar scan_context_dump \
    && cmake --install build --prefix /usr/local \
    && pip install --no-cache-dir --no-deps . \
    && rm -rf build

RUN useradd --create-home slam
USER slam
WORKDIR /data
