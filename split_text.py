import os

input_file = "life3_cleaned.txt"

with open(input_file, "r", encoding="utf-8") as f:
    text = f.read()

words = text.split()
chunk_size = 2000
chunks = [words[i:i+chunk_size] for i in range(0, len(words), chunk_size)]

os.makedirs("chunks", exist_ok=True)

for i, chunk in enumerate(chunks, start=1):
    chunk_text = " ".join(chunk)
    with open(f"chunks/chunk_{i}.txt", "w", encoding="utf-8") as f:
        f.write(chunk_text)

print(f"Splitting complete. Created {len(chunks)} chunks in /chunks folder")
