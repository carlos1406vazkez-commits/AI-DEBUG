import re


def split_into_chunks(text):

    pattern = r"(\d+\.\sTT\d+_[A-Z0-9_]+)"

    matches = list(re.finditer(pattern, text))

    chunks = []

    for i in range(len(matches)):

        start = matches[i].start()

        if i + 1 < len(matches):
            end = matches[i + 1].start()
        else:
            end = len(text)

        chunk = text[start:end].strip()

        # SOLO casos reales
        if (
            "Symptom Description:" in chunk
            or
            "Troubleshooting Actions:" in chunk
        ):

            chunks.append(chunk)

    return chunks