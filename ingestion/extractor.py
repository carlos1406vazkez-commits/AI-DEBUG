import re


def extract_issues(chunks):

    extracted = []

    for chunk in chunks:

        # Ignorar basura o chunks inválidos
        if "TT2_" not in chunk:
            continue

        issue = {}

        # -------------------------
        # TEST NAME
        # -------------------------
        test_match = re.search(
            r"(TT\d+_[A-Z0-9_]+)",
            chunk
        )

        if test_match:
            issue["test_name"] = test_match.group(1)

        # -------------------------
        # SYMPTOM DESCRIPTION
        # -------------------------
        symptom_desc = re.search(
            r"Symptom Description:\s*(.*?)\s*Symptom Code:",
            chunk,
            re.DOTALL
        )

        if symptom_desc:
            issue["symptom_description"] = (
                symptom_desc.group(1).strip()
            )

        # -------------------------
        # SYMPTOM CODE
        # -------------------------
        symptom_code = re.search(
            r"Symptom Code:\s*(.*?)\s*Failure Symptom",
            chunk,
            re.DOTALL
        )

        if symptom_code:
            issue["symptom_code"] = (
                symptom_code.group(1).strip()
            )

        # -------------------------
        # FAILURE SYMPTOM
        # -------------------------
        failure_symptom = re.search(
            r"Failure Symptom:\s*(.*?)\s*Failure Analysis:",
            chunk,
            re.DOTALL
        )

        if failure_symptom:
            issue["failure_symptom"] = (
                failure_symptom.group(1).strip()
            )

        # -------------------------
        # FAIL ANALYSIS
        # -------------------------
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

        # -------------------------
        # TROUBLESHOOTING ACTIONS
        # -------------------------
        actions = re.search(
            r"Troubleshooting Actions:\s*(.*)",
            chunk,
            re.DOTALL
        )

        if actions:
            issue["troubleshooting_actions"] = (
                actions.group(1).strip()
            )

        # -------------------------
        # RAW TEXT
        # -------------------------
        issue["raw_text"] = chunk

        # -------------------------
        # COMBINED TEXT (IA)
        # -------------------------
        issue["combined_text"] = f"""
        Test Name:
        {issue.get('test_name', '')}

        Symptom Description:
        {issue.get('symptom_description', '')}

        Symptom Code:
        {issue.get('symptom_code', '')}

        Failure Symptom:
        {issue.get('failure_symptom', '')}

        Failure Analysis:
        {issue.get('fail_analysis', '')}

        Troubleshooting Actions:
        {issue.get('troubleshooting_actions', '')}
        """

        extracted.append(issue)

    return extracted