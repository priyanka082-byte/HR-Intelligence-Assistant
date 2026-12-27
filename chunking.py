
def chunk_text(text, size=80, overlap=20):
    words = text.split()
    chunks = []

    step = size - overlap

    for i in range(0, len(words), step):
        chunk = words[i:i + size]
        chunks.append(" ".join(chunk))

        if i + size >= len(words):
            break

    return chunks
