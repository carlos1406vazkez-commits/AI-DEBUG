import re


def detect_hardware_patterns(log_text):

    patterns = []

    text = log_text.lower()

    # ==========================================
    # PCIe Width Downgrade
    # ==========================================
    if (
        "expected: x8" in text
        and
        "actual: x4" in text
    ):

        patterns.append({

            "type": "PCIe Lane Downgrade",

            "severity": "HIGH",

            "description":
            "PCIe link downgraded from x8 to x4"
        })

    # ==========================================
    # GPU Missing
    # ==========================================
    if (
        "gpu missing" in text
        or
        "failed to test pcie devices" in text
    ):

        patterns.append({

            "type": "GPU Enumeration Failure",

            "severity": "HIGH",

            "description":
            "GPU not detected on PCIe bus"
        })

    # ==========================================
    # PCIe Retrain
    # ==========================================
    if "retrain" in text:

        patterns.append({

            "type": "PCIe Retrain",

            "severity": "MEDIUM",

            "description":
            "PCIe instability or link retraining"
        })

    # ==========================================
    # Fan Critical
    # ==========================================
    if (
        "fan critical" in text
        or
        "out_of_range_error" in text
    ):

        patterns.append({

            "type": "Thermal / Fan Issue",

            "severity": "HIGH",

            "description":
            "Fan instability or thermal issue"
        })

    # ==========================================
    # DIMM / Memory
    # ==========================================
    if (
        "dimm" in text
        or
        "memory training" in text
    ):

        patterns.append({

            "type": "Memory Training Failure",

            "severity": "HIGH",

            "description":
            "DIMM or memory initialization issue"
        })

    # ==========================================
    # ROOT PORT
    # ==========================================
    if "root_port" in text:

        patterns.append({

            "type": "PCIe Root Port",

            "severity": "MEDIUM",

            "description":
            "Root port related PCIe issue"
        })

    # ==========================================
    # PEX DSP
    # ==========================================
    if "pex_dsp" in text:

        patterns.append({

            "type": "PEX DSP Issue",

            "severity": "MEDIUM",

            "description":
            "PCIe switch / DSP related issue"
        })

    return patterns