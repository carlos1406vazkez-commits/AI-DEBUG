import re


def keyword_score(query, issue):

    score = 0

    query = query.lower()

    combined = issue.get(
        "combined_text",
        ""
    ).lower()

    # ==========================================
    # PCIe
    # ==========================================
    if "pcie" in query and "pcie" in combined:
        score += 20

    # ==========================================
    # GPU
    # ==========================================
    if "gpu" in query and "gpu" in combined:
        score += 20

    # ==========================================
    # FAN
    # ==========================================
    if "fan" in query and "fan" in combined:
        score += 15

    # ==========================================
    # DIMM
    # ==========================================
    if "dimm" in query and "dimm" in combined:
        score += 20

    # ==========================================
    # ROOT PORT
    # ==========================================
    if (
        "root_port" in query
        and
        "root_port" in combined
    ):

        score += 25

    # ==========================================
    # PEX DSP
    # ==========================================
    if (
        "pex_dsp" in query
        and
        "pex_dsp" in combined
    ):

        score += 25

    # ==========================================
    # X8/X4 downgrade
    # ==========================================
    if (
        "expected: x8" in query
        and
        "actual: x4" in query
    ):

        score += 30

    return score