import fitz  # PyMuPDF

# Open your PDF
pdf_path = "Life3.0.pdf"   # put your PDF in the same folder as this script
doc = fitz.open(pdf_path)

# Extract all text
full_text = ""
for page_num, page in enumerate(doc, start=1):
    text = page.get_text("text")  # extract text from page
    full_text += f"\n--- Page {page_num} ---\n{text}"

# Save to a text file
with open("life3_text.txt", "w", encoding="utf-8") as f:
    f.write(full_text)

print("✅ Text extraction complete. Saved as life3_text.txt")
