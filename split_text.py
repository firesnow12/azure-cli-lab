from typing import List


def _validate_split_params(max_length: int, overlap: int) -> None:
    if max_length <= 0 or overlap < 0 or overlap >= max_length:
        raise ValueError("max_length must be positive and overlap must be in [0, max_length)")


def split_text(text: str, max_length: int, overlap: int) -> List[str]:
    if text == "":
        return []
    _validate_split_params(max_length, overlap)

    chunks = []
    start = 0

    while start < len(text):
        end = min(start + max_length, len(text))
        chunks.append(text[start:end])
        if end == len(text):
            break
        start = end - overlap

    return chunks
