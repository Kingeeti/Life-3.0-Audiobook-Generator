import re
import os

input_file = "life3_text.txt"
output_file = "life3_cleaned.txt"

if not os.path.exists(input_file):
    print(f"ERROR: {input_file} not found in this folder.")
    exit()

with open(input_file, "r", encoding="utf-8") as f:
    text = f.read()

print(f"Original text length: {len(text)} characters")

text = re.sub(r"--- Page \d+ ---", "", text)

text = re.sub(r"\n{2,}", "\n", text).strip()

with open(output_file, "w", encoding="utf-8") as f:
    f.write(text)

print(f"Cleaning complete. Saved as {output_file}")
print(f"Cleaned text length: {len(text)} characters")
