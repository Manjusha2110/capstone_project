def split_documents(
        pages,
        chunk_size=1000,
        overlap=200):

    chunks = []

    for page in pages:

        text = page["text"]

        start = 0

        while start < len(text):

            end = start + chunk_size

            chunk = text[start:end]

            chunks.append(
                {
                    "page": page["page"],
                    "text": chunk
                }
            )

            start += chunk_size - overlap

    return chunks