from ingestion.pdf_parser import extract_pdf_text

text = extract_pdf_text(
    "data/raw_pdfs/teton3.pdf"
)

print(text[:5000])