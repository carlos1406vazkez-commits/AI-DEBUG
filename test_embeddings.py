from ingestion.pdf_parser import extract_pdf_text
from ingestion.chunker import split_into_chunks
from ingestion.extractor import extract_issues

from ai.embeddings import create_embedding


text = extract_pdf_text(
    "data/raw_pdfs/teton3.pdf"
)

chunks = split_into_chunks(text)

issues = extract_issues(chunks)

embedding = create_embedding(
    issues[0]["combined_text"]
)

print(len(embedding))

print(embedding[:10])