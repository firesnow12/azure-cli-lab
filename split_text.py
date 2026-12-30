from typing import List


def split_text(text: str, max_length: int, overlap: int) -> List[str]:
    if text == "":
        return []
    if max_length <= 0 or overlap < 0 or overlap >= max_length:
        raise ValueError("max_length must be positive and overlap must be in [0, max_length)")

    chunks = []
    start = 0

    while start < len(text):
        end = min(start + max_length, len(text))
        chunks.append(text[start:end])
        if end == len(text):
            break
        start = end - overlap

    return chunks
