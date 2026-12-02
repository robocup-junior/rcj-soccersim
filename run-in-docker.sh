#!/bin/bash
# Note that this assumes a Debian distribution
set -e

UV_VERSION=0.9.18
REPO_DIR="$(cd "$(dirname "$0")" && pwd)"
VENV_DIR=/opt/rcj-soccersim-venv

apt-get -qq update
apt-get -qq install -y curl > /dev/null
curl -LsSf "https://astral.sh/uv/${UV_VERSION}/install.sh" \
    | env UV_INSTALL_DIR=/usr/local/bin UV_NO_MODIFY_PATH=1 sh -s -- -q

# Python 3.14 together with the libraries available to robot controllers.
# The virtualenv lives outside of the mounted repository so that no
# root-owned files end up on the host.
UV_PROJECT_ENVIRONMENT="$VENV_DIR" \
    uv sync -q --locked --no-install-project --only-group robot \
    --project "$REPO_DIR"

# Webots runs controllers with `python3` found on PATH
export PATH="$VENV_DIR/bin:$PATH"

xvfb-run /usr/local/webots/webots --stdout --stderr --batch --mode=fast "$1"
