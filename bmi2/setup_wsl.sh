#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"

sudo apt update
sudo apt upgrade -y
sudo apt install -y \
  build-essential \
  git \
  zip \
  unzip \
  openjdk-17-jdk \
  python3 \
  python3-pip \
  python3-venv \
  libffi-dev \
  libssl-dev \
  zlib1g-dev \
  libjpeg-dev \
  autoconf \
  automake \
  libtool \
  pkg-config

python3 -m venv .venv-wsl
source .venv-wsl/bin/activate

python -m pip install --upgrade pip setuptools wheel
python -m pip install --upgrade buildozer cython==0.29.33
python -m pip install kivy matplotlib

echo "WSL setup completed."
