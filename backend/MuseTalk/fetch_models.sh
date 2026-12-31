#!/usr/bin/env bash
# Download the model files needed by MuseTalk 1.5 inference.
set -u
cd "$(dirname "$0")"
mkdir -p models/musetalkV15 models/sd-vae models/whisper models/face-parse-bisent

get() { # url dest
  echo "[$(date +%T)] START $2"
  curl -sSL --retry 5 --retry-delay 3 -C - -o "$2" "$1"
  rc=$?
  echo "[$(date +%T)] DONE($rc) $2 $(stat -c%s "$2" 2>/dev/null)"
}

H=https://huggingface.co
get "$H/TMElyralab/MuseTalk/resolve/main/musetalkV15/musetalk.json" models/musetalkV15/musetalk.json
get "$H/TMElyralab/MuseTalk/resolve/main/musetalkV15/unet.pth" models/musetalkV15/unet.pth
get "$H/stabilityai/sd-vae-ft-mse/resolve/main/config.json" models/sd-vae/config.json
get "$H/stabilityai/sd-vae-ft-mse/resolve/main/diffusion_pytorch_model.bin" models/sd-vae/diffusion_pytorch_model.bin
get "$H/openai/whisper-tiny/resolve/main/config.json" models/whisper/config.json
get "$H/openai/whisper-tiny/resolve/main/pytorch_model.bin" models/whisper/pytorch_model.bin
get "$H/openai/whisper-tiny/resolve/main/preprocessor_config.json" models/whisper/preprocessor_config.json
get "$H/ManyOtherFunctions/face-parse-bisent/resolve/main/79999_iter.pth" models/face-parse-bisent/79999_iter.pth
get "$H/ManyOtherFunctions/face-parse-bisent/resolve/main/resnet18-5c106cde.pth" models/face-parse-bisent/resnet18-5c106cde.pth
echo "ALL_DOWNLOADS_FINISHED"
