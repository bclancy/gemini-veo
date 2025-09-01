# Use the official Python slim-bookworm image as the base.
# This provides a minimal Debian environment with Python pre-installed.
FROM ghcr.io/astral-sh/uv:python3.14-rc-bookworm

# Set the working directory inside the container.
WORKDIR /app

# We also clean up the apt cache to keep the image small.
RUN apt-get update && apt-get install -y \
    && rm -rf /var/lib/apt/lists/*

# Install Taskfile using its official install script.
# The script downloads the latest binary and places it in /usr/local/bin.
# RUN curl -sL https://taskfile.dev/install.sh | sh
RUN sh -c "$(curl --location https://taskfile.dev/install.sh)" -- -d -b /usr/local/bin

# Add the directory where `uv` and its executables will be installed to the PATH.
ENV PATH="/root/.local/bin:$PATH"

# Copy the rest of the application code into the container.
# COPY . .

# Set the default command for the container.
# This will list the available tasks when the container is run.
# CMD ["task", "--list"]