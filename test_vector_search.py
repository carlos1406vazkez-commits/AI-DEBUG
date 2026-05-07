from ingestion.pdf_parser import extract_pdf_text
from ingestion.chunker import split_into_chunks
from ingestion.extractor import extract_issues

from ai.embeddings import create_embedding
from ai.vector_store import VectorStore
from ai.reasoning import generate_response


# =====================================================
# LOAD PDF
# =====================================================
print("\nLoading PDF...\n")

text = extract_pdf_text(
    "data/raw_pdfs/teton3.pdf"
)

print("PDF loaded successfully")


# =====================================================
# SPLIT INTO CHUNKS
# =====================================================
print("\nCreating semantic chunks...\n")

chunks = split_into_chunks(text)

print(f"Chunks found: {len(chunks)}")


# =====================================================
# EXTRACT STRUCTURED ISSUES
# =====================================================
print("\nExtracting troubleshooting issues...\n")

issues = extract_issues(chunks)

print(f"Issues extracted: {len(issues)}")


# =====================================================
# CREATE VECTOR DATABASE
# =====================================================
print("\nCreating vector database...\n")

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
            f"Indexed issue {i+1}: "
            f"{issue.get('test_name', 'UNKNOWN')}"
        )

    except Exception as e:

        print(
            f"Failed indexing issue {i+1}"
        )

        print(e)

print("\n")
print("=" * 60)
print(f"TOTAL INDEXED ISSUES: {len(issues)}")
print("=" * 60)


# =====================================================
# TEST QUERY
# =====================================================
query = """
GPU link down on JBOG
PCIe bus mismatch
"""

print("\n")
print("=" * 60)
print("USER QUERY")
print("=" * 60)
print(query)


# =====================================================
# CREATE QUERY EMBEDDING
# =====================================================
query_embedding = create_embedding(query)


# =====================================================
# SEARCH VECTOR DATABASE
# =====================================================
results = db.search(
    query_embedding,
    top_k=3
)


# =====================================================
# GENERATE AI RESPONSE
# =====================================================
response = generate_response(
    query,
    results
)


# =====================================================
# PRINT RESPONSE
# =====================================================
print("\n")
print("=" * 60)
print("AI TROUBLESHOOTING RESPONSE")
print("=" * 60)

print(response)

print("\n")
print("=" * 60)
print("END OF REPORT")
print("=" * 60)