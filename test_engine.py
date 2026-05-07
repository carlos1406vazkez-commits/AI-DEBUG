from ai.search_engine import TroubleshootingEngine
from ai.reasoning import generate_response


# =====================================================
# LOAD ENGINE
# =====================================================
print("\nLoading AI Troubleshooting Engine...\n")

engine = TroubleshootingEngine()

print("Engine loaded successfully")


# =====================================================
# MAIN LOOP
# =====================================================
while True:

    print("\n")
    print("=" * 70)

    query = input(
        "\nEnter issue/log (or type exit):\n\n"
    )

    if query.lower() == "exit":
        break

    # =================================================
    # SEARCH
    # =================================================
    results = engine.search(
        query,
        top_k=3
    )

    # =================================================
    # GENERATE RESPONSE
    # =================================================
    response = generate_response(
        query,
        results
    )

    # =================================================
    # PRINT RESPONSE
    # =================================================
    print("\n")
    print("=" * 70)
    print("AI TROUBLESHOOTING REPORT")
    print("=" * 70)

    print(response)

    print("\n")
    print("=" * 70)