import re


def clean_text(text):

    # ==========================================
    # REMOVE PDF GARBAGE
    # ==========================================
    patterns_to_remove = [

        r"Subject:.*?Guide",
        r"Effective Date:.*?",
        r"Page:\s+\d+\s+of\s+\d+",
        r"Wiwynn Confidential",
        r"Troubleshooting Guide",
        r"Rev\.:.*?"
    ]

    for pattern in patterns_to_remove:

        text = re.sub(
            pattern,
            "",
            text,
            flags=re.DOTALL
        )

    # ==========================================
    # REMOVE EXTRA SPACES
    # ==========================================
    text = re.sub(
        r"\n{3,}",
        "\n\n",
        text
    )

    text = re.sub(
        r"[ \t]{2,}",
        " ",
        text
    )

    return text.strip()


# =====================================================
# MAIN EXTRACTION
# =====================================================
def extract_issues(chunks):

    extracted = []

    for chunk in chunks:

        # ==========================================
        # CLEAN CHUNK
        # ==========================================
        chunk = clean_text(chunk)

        # ==========================================
        # IGNORE INVALID CHUNKS
        # ==========================================
        if "TT2_" not in chunk:

            continue

        issue = {}

        # ==========================================
        # TEST NAME
        # ==========================================
        test_match = re.search(
            r"(TT\d+_[A-Z0-9_]+)",
            chunk
        )

        if test_match:

            issue["test_name"] = (
                test_match.group(1).strip()
            )

        # ==========================================
        # SYMPTOM DESCRIPTION
        # ==========================================
        symptom_desc = re.search(
            r"Symptom Description:\s*(.*?)\s*Symptom Code:",
            chunk,
            re.DOTALL
        )

        if symptom_desc:

            issue["symptom_description"] = (
                symptom_desc.group(1).strip()
            )

        # ==========================================
        # SYMPTOM CODE
        # ==========================================
        symptom_code = re.search(
            r"Symptom Code:\s*(.*?)\s*Failure Symptom",
            chunk,
            re.DOTALL
        )

        if symptom_code:

            issue["symptom_code"] = (
                symptom_code.group(1).strip()
            )

        # ==========================================
        # FAILURE SYMPTOM
        # ==========================================
        failure_symptom = re.search(
            r"Failure Symptom:\s*(.*?)\s*Failure Analysis:",
            chunk,
            re.DOTALL
        )

        # PDFs alternativos
        if not failure_symptom:

            failure_symptom = re.search(
                r"Failure Symptom 1:\s*(.*?)\s*Failure Analysis:",
                chunk,
                re.DOTALL
            )

        if failure_symptom:

            issue["failure_symptom"] = (
                failure_symptom.group(1).strip()
            )

        # ==========================================
        # FAILURE ANALYSIS
        # ==========================================
        fail_analysis = re.search(
            r"Failure Analysis:\s*(.*?)\s*Troubleshooting Actions:",
            chunk,
            re.DOTALL
        )

        # Algunos PDFs usan "Fail Analysis"
        if not fail_analysis:

            fail_analysis = re.search(
                r"Fail Analysis:\s*(.*?)\s*Troubleshooting Actions:",
                chunk,
                re.DOTALL
            )

        if fail_analysis:

            issue["fail_analysis"] = (
                fail_analysis.group(1).strip()
            )

        # ==========================================
        # TROUBLESHOOTING ACTIONS
        # ==========================================
        actions = re.search(
            r"Troubleshooting Actions:\s*(.*)",
            chunk,
            re.DOTALL
        )

        if actions:

            cleaned_actions = (
                actions.group(1).strip()
            )

            # REMOVE PAGE GARBAGE
            cleaned_actions = re.sub(
                r"Subject:.*",
                "",
                cleaned_actions,
                flags=re.DOTALL
            )

            issue["troubleshooting_actions"] = (
                cleaned_actions.strip()
            )

        # ==========================================
        # FAILURE TYPE
        # ==========================================
        issue["failure_type"] = "Unknown"

        # ==========================================
        # COMBINED TEXT
        # ==========================================
        issue["combined_text"] = f"""
        {issue.get('test_name', '')}

        {issue.get('symptom_description', '')}

        {issue.get('failure_symptom', '')}

        {issue.get('fail_analysis', '')}
        """

        combined_lower = (
            issue["combined_text"].lower()
        )

        # PCIe / GPU
        if (
            "gpu" in combined_lower
            or
            "pcie" in combined_lower
            or
            "root_port" in combined_lower
            or
            "pex" in combined_lower
        ):

            issue["failure_type"] = (
                "PCIe/GPU"
            )

        # THERMAL
        elif (
            "fan" in combined_lower
            or
            "thermal" in combined_lower
            or
            "temperature" in combined_lower
        ):

            issue["failure_type"] = (
                "Thermal"
            )

        # MEMORY
        elif (
            "dimm" in combined_lower
            or
            "memory" in combined_lower
            or
            "ecc" in combined_lower
        ):

            issue["failure_type"] = (
                "Memory"
            )

        # NETWORK
        elif (
            "osfp" in combined_lower
            or
            "ethernet" in combined_lower
            or
            "link down" in combined_lower
        ):

            issue["failure_type"] = (
                "Network"
            )

        # STORAGE
        elif (
            "nvme" in combined_lower
            or
            "ssd" in combined_lower
            or
            "drive" in combined_lower
        ):

            issue["failure_type"] = (
                "Storage"
            )

        # ==========================================
        # RAW TEXT
        # ==========================================
        issue["raw_text"] = chunk

        # ==========================================
        # APPEND
        # ==========================================
        extracted.append(issue)

    return extracted