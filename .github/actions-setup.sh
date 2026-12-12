#!/usr/bin/env bash
set -euo pipefail
sudo apt-get update -qq && sudo apt-get install -y -qq ffmpeg libcairo2 >/dev/null
pip install -q -r pipeline/requirements.txt
mkdir -p models
[ -f models/kokoro-v1.0.onnx ] || curl -sSL -o models/kokoro-v1.0.onnx https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx
[ -f models/voices-v1.0.bin ] || curl -sSL -o models/voices-v1.0.bin https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
