from ingestion.pdf_parser import extract_pdf_text
from ingestion.chunker import split_into_chunks
from ingestion.extractor import extract_issues

from ai.embeddings import create_embedding
from ai.vector_store import VectorStore


# =====================================================
# LOAD PDF
# =====================================================
print("\nLoading PDF...\n")

text = extract_pdf_text(
    "data/raw_pdfs/teton3.pdf"
)

print("PDF loaded")


# =====================================================
# CREATE CHUNKS
# =====================================================
print("\nCreating chunks...\n")

chunks = split_into_chunks(text)

print(f"Chunks found: {len(chunks)}")


# =====================================================
# EXTRACT ISSUES
# =====================================================
print("\nExtracting issues...\n")

issues = extract_issues(chunks)

print(f"Issues extracted: {len(issues)}")


# =====================================================
# VECTOR STORE
# =====================================================
db = VectorStore()


# =====================================================
# CREATE EMBEDDINGS
# =====================================================
print("\nGenerating embeddings...\n")

for i, issue in enumerate(issues):

    try:

        embedding = create_embedding(
            issue["combined_text"]
        )

        db.add(
            embedding,
            issue
        )

        print(
            f"Indexed {i+1}: "
            f"{issue.get('test_name')}"
        )

    except Exception as e:

        print(f"Error on issue {i+1}")

        print(e)


# =====================================================
# SAVE DATABASE
# =====================================================
print("\nSaving vector database...\n")

db.save(
    "data/vector_db"
)

print("\nKnowledge base created successfully.")