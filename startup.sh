#!/usr/bin/env bash
set -euo pipefail

# Install uv
curl -LsSf https://astral.sh/uv/install.sh | sh

# Make uv available in this shell session (installer adds to PATH for future shells,
# but won't be picked up until a new shell/session unless sourced)
export PATH="$HOME/.local/bin:$PATH"

# Install deps directly into system Python (no venv — containerized env)
uv pip install --system fastapi[standard] pandas scikit-learn fastparquet lxml