from ai.hardware_parser import (
    detect_hardware_patterns
)


def generate_response(query, results):

    # =================================================
    # NO RESULTS
    # =================================================
    if not results:

        return """
Issue not found in TSG.
No similar troubleshooting cases detected.
"""

    response = []

    # =================================================
    # DETECT HARDWARE PATTERNS
    # =================================================
    hardware_patterns = detect_hardware_patterns(
        query
    )

    # =================================================
    # HARDWARE PATTERNS SECTION
    # =================================================
    if hardware_patterns:

        response.append(
            "\nDETECTED HARDWARE PATTERNS:\n"
        )

        for pattern in hardware_patterns:

            response.append(
                f"""
TYPE:
{pattern['type']}

SEVERITY:
{pattern['severity']}

DESCRIPTION:
{pattern['description']}
"""
            )

    # =================================================
    # USER ISSUE
    # =================================================
    response.append(
        f"""
================================================
USER ISSUE
================================================

{query}
"""
    )

    # =================================================
    # SIMILAR CASES
    # =================================================
    response.append(
        """
================================================
MOST SIMILAR TSG CASES
================================================
"""
    )

    # =================================================
    # RESULTS LOOP
    # =================================================
    for i, result in enumerate(results):

        issue = result["data"]

        score = result["score"]

        # Lower distance = higher confidence
        confidence = max(
            0,
            min(
                100,
                100 - score
            )
        )
        # ---------------------------------------------
        # LOW CONFIDENCE WARNING
        # ---------------------------------------------
        warning = ""

        if confidence < 40:

            warning = """
WARNING:
Low confidence match.
Issue may not explicitly exist in current TSG.
"""

        # ---------------------------------------------
        # CASE RESPONSE
        # ---------------------------------------------
        response.append(
            f"""
================================================

CASE {i+1}

CONFIDENCE:
{confidence:.2f}%

{warning}

TEST:
{issue.get('test_name', 'Unknown')}

SYMPTOM:
{issue.get('symptom_description', 'Unknown')}

FAIL ANALYSIS:
{issue.get('fail_analysis', 'Unknown')}

ACTIONS:
{issue.get('troubleshooting_actions', 'Unknown')}
"""
        )

    # =================================================
    # FINAL RESPONSE
    # =================================================
    return "\n".join(response)