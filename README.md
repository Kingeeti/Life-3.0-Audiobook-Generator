# Life-3.0-Audiobook-Generator
This project converts text chunks into speech using Coqui TTS and then merges them into a full audiobook.
A Streamlit app is included so you can listen to or download the audiobook directly from your browser.
Features
Convert text files (chunks/chunk_*.txt) into natural speech
Voice cloning using your own sample (my_voice.wav)
Automatically merge all audio chunks into a single audiobook
Streamlit web app to listen online and download the audiobook
Tech Stack
Coqui TTS
 – Text-to-Speech engine
Streamlit
 – Interactive web app
pydub
 – Audio merging and processing
 Project Structure:
 .
├── chunks/                # Text chunks (chunk_1.txt, chunk_2.txt, …)
├── audio_chunks/          # Generated audio chunks
├── my_voice.wav           # Voice sample (used for cloning)
├── life3.0 audiobook.wav  # Final merged audiobook
├── audiobook_generate_coqui.py   # Generate audiobook script
├── merge_audio.py                 # Merge audio chunks
├── app.py                          # Streamlit web app
└── requirements.txt                # Dependencies
Generate audiobook:
python audiobook_generate_coqui.py
python merge_audio.py
Run Streamlit app:
streamlit run app.py
Open in browser at:
http://localhost:8501
