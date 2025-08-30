import os, glob, sys
from TTS.api import TTS

VOICE = "my_voice.wav"            
LANG  = "en"                      
CHUNK_GLOB = "chunks/chunk_*.txt" 
OUT_DIR = "audio_chunks"

def fail(msg):
    print(f"{msg}")
    sys.exit(1)

if not os.path.exists(VOICE):
    fail(f"Voice sample not found: {VOICE}")

chunk_files = sorted(glob.glob(CHUNK_GLOB), key=lambda p: int(os.path.splitext(os.path.basename(p))[0].split("_")[1]))

print(f"Found {len(chunk_files)} text chunks.")
if not chunk_files:
    fail("No chunk_*.txt files found in 'chunks/'.")

print("Loading Coqui TTS model (your_tts)...")
tts = TTS(model_name="tts_models/multilingual/multi-dataset/your_tts")
print("Model loaded.")

print("Generating sanity.wav")
tts.tts_to_file(
    text="Sanity check. Your TTS is working.",
    speaker_wav=VOICE,
    language=LANG,
    file_path="sanity.wav"
)

os.makedirs(OUT_DIR, exist_ok=True)
for i, path in enumerate(chunk_files, 1):
    with open(path, "r", encoding="utf-8") as f:
        text = f.read().strip()
    if not text:
        print(f"{os.path.basename(path)} is empty. Skipping.")
        continue
    out_path = os.path.join(OUT_DIR, f"chunk_{i}.wav")
    print(f"[{i}/{len(chunk_files)}] Generating {out_path} ...")
    tts.tts_to_file(text=text, speaker_wav=VOICE, language=LANG, file_path=out_path)

print("All audio chunks are now in 'audio_chunks/'")
