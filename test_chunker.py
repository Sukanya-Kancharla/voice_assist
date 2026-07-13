from rag.chunker import DocumentChunker

text = """
Retrieval Augmented Generation helps improve factual accuracy.
"""

chunker = DocumentChunker()

chunks = chunker.split_text(text)

for index, chunk in enumerate(chunks, start=1):
    print(f"\nChunk {index}")
    print(chunk)