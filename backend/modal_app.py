"""Modal GPU deployment for the Avaar backend.

Deploys the full FastAPI backend (main.py) on a T4 GPU. The image includes
MuseTalk 1.5 and its model weights. Job and avatar data persist in Modal
Volumes, and TTS weights persist in a separate volume.

Deploy:
  backend\\venv\\Scripts\\python.exe -m modal setup   # once, in a browser
  backend\\venv\\Scripts\\python.exe -m modal deploy backend/modal_app.py

Then set NEXT_PUBLIC_BACKEND_URL in Vercel to the printed URL.
"""

from __future__ import annotations

from pathlib import Path

import modal

BACKEND_DIR = Path(__file__).resolve().parent

app = modal.App("avaar-backend")

tts_volume = modal.Volume.from_name("avaar-tts-cache", create_if_missing=True)
jobs_volume = modal.Volume.from_name("avaar-jobs-data", create_if_missing=True)
avatars_volume = modal.Volume.from_name("avaar-avatars-data", create_if_missing=True)

image = (
    modal.Image.debian_slim(python_version="3.11")
    .apt_install("ffmpeg", "git", "curl", "libgl1", "libglib2.0-0", "libsndfile1")
    .pip_install("numpy<2.0")
    .pip_install(
        "torch==2.6.0",
        "torchaudio==2.6.0",
        extra_index_url="https://download.pytorch.org/whl/cu124",
    )
    .pip_install(
        "transformers==4.46.3",
        "coqpit==0.0.17",
        "TTS==0.22.0",
        "fastapi>=0.110.0",
        "uvicorn[standard]>=0.29",
        "python-multipart>=0.0.9",
        "aiofiles>=23.2.1",
        "opencv-python-headless>=4.8.0",
        "face-alignment>=1.4.1",
        "gdown>=5.1.0",
        "librosa>=0.10.0",
        "scipy>=1.11.0",
        "tqdm>=4.66.0",
        "psutil>=5.9",
        "soundfile>=0.12",
    )
    .run_commands(
        "git clone https://github.com/TMElyralab/MuseTalk.git /app/MuseTalk",
        "mkdir -p /app/MuseTalk/models/musetalkV15 /app/MuseTalk/models/sd-vae /app/MuseTalk/models/whisper /app/MuseTalk/models/face-parse-bisent",
        "curl -sSL --retry 5 -o /app/MuseTalk/models/musetalkV15/musetalk.json https://huggingface.co/TMElyralab/MuseTalk/resolve/main/musetalkV15/musetalk.json",
        "curl -sSL --retry 5 -o /app/MuseTalk/models/musetalkV15/unet.pth https://huggingface.co/TMElyralab/MuseTalk/resolve/main/musetalkV15/unet.pth",
        "curl -sSL --retry 5 -o /app/MuseTalk/models/sd-vae/config.json https://huggingface.co/stabilityai/sd-vae-ft-mse/resolve/main/config.json",
        "curl -sSL --retry 5 -o /app/MuseTalk/models/sd-vae/diffusion_pytorch_model.bin https://huggingface.co/stabilityai/sd-vae-ft-mse/resolve/main/diffusion_pytorch_model.bin",
        "curl -sSL --retry 5 -o /app/MuseTalk/models/whisper/config.json https://huggingface.co/openai/whisper-tiny/resolve/main/config.json",
        "curl -sSL --retry 5 -o /app/MuseTalk/models/whisper/pytorch_model.bin https://huggingface.co/openai/whisper-tiny/resolve/main/pytorch_model.bin",
        "curl -sSL --retry 5 -o /app/MuseTalk/models/whisper/preprocessor_config.json https://huggingface.co/openai/whisper-tiny/resolve/main/preprocessor_config.json",
        "curl -sSL --retry 5 -o /app/MuseTalk/models/face-parse-bisent/79999_iter.pth https://huggingface.co/ManyOtherFunctions/face-parse-bisent/resolve/main/79999_iter.pth",
        "curl -sSL --retry 5 -o /app/MuseTalk/models/face-parse-bisent/resnet18-5c106cde.pth https://download.pytorch.org/models/resnet18-5c106cde.pth",
        "mkdir -p /app/MuseTalk/utils/face_detection/detection/sfd",
        "curl -sSL --retry 5 -o /app/MuseTalk/utils/face_detection/detection/sfd/s3fd.pth "
        "https://www.adrianbulat.com/downloads/python-fan/s3fd-619a316812.pth",
        "git clone https://github.com/Rudrabha/Wav2Lip.git /app/Wav2Lip",
        "mkdir -p /app/Wav2Lip/checkpoints /app/Wav2Lip/face_detection/detection/sfd /app/Wav2Lip/temp",
        "curl -sSL --retry 5 -o /app/Wav2Lip/checkpoints/wav2lip_gan.pth "
        "https://huggingface.co/Nekochu/Wav2Lip/resolve/main/wav2lip_gan.pth",
        "curl -sSL --retry 5 -o /app/Wav2Lip/face_detection/detection/sfd/s3fd.pth "
        "https://www.adrianbulat.com/downloads/python-fan/s3fd-619a316812.pth",
    )
    .env({"COQUI_TOS_AGREED": "1", "PYTHONUNBUFFERED": "1", "CORS_ORIGINS": "*"})
    .add_local_file(str(BACKEND_DIR / "main.py"), remote_path="/app/main.py")
    .add_local_file(str(BACKEND_DIR / "avatar_voice.py"), remote_path="/app/avatar_voice.py")
    .add_local_file(str(BACKEND_DIR / "fast_render.py"), remote_path="/app/fast_render.py")
    .add_local_file(str(BACKEND_DIR / "fish_voice.py"), remote_path="/app/fish_voice.py")
    .add_local_file(str(BACKEND_DIR / "fish_worker.py"), remote_path="/app/fish_worker.py")
    .add_local_file(str(BACKEND_DIR / "lip_sync.py"), remote_path="/app/lip_sync.py")
    .add_local_file(str(BACKEND_DIR / "reference_audio.py"), remote_path="/app/reference_audio.py")
    .add_local_file(str(BACKEND_DIR / "v5_profile.py"), remote_path="/app/v5_profile.py")
    .add_local_file(str(BACKEND_DIR / "video_utils.py"), remote_path="/app/video_utils.py")
    .add_local_file(str(BACKEND_DIR / "voice_clone.py"), remote_path="/app/voice_clone.py")
    .add_local_file(str(BACKEND_DIR / "voice_match.py"), remote_path="/app/voice_match.py")
    .add_local_file(str(BACKEND_DIR / "wav2lip_inference.py"), remote_path="/app/Wav2Lip/inference.py")
)


@app.function(
    image=image,
    gpu="T4",
    timeout=14400,
    volumes={
        "/root/.local/share/tts": tts_volume,
        "/app/jobs": jobs_volume,
        "/app/avatars": avatars_volume,
    },
)
@modal.asgi_app()
def fastapi_app():
    import sys

    sys.path.insert(0, "/app")
    # main.py creates jobs/ and avatars/ at import time; volumes already mount them.
    from main import app as fastapi_application

    return fastapi_application
