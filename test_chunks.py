from ingestion.pdf_parser import extract_pdf_text
from ingestion.chunker import split_into_chunks

text = extract_pdf_text(
    "data/raw_pdfs/teton3.pdf"
)

chunks = split_into_chunks(text)

print(f"Chunks encontrados: {len(chunks)}")

print(chunks[10])