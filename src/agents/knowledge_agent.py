from pathlib import Path
from pypdf import PdfReader


class KnowledgeAgent:
    """
    Knowledge Agent responsible for loading documents
    and dividing their content into smaller chunks.
    """

    def load_document(self, file_path: str) -> list[dict]:

        path = Path(file_path)

        if not path.exists():
            raise FileNotFoundError(
                f"Document not found: {file_path}"
            )

        documents = []

        # Extract text from PDF
        if path.suffix.lower() == ".pdf":

            reader = PdfReader(str(path))

            for page_number, page in enumerate(
                reader.pages, start=1
            ):

                text = page.extract_text() or ""

                if text.strip():
                    documents.append({
                        "content": text,
                        "source": path.name,
                        "page": page_number
                    })

        # Extract text from TXT
        elif path.suffix.lower() == ".txt":

            text = path.read_text(
                encoding="utf-8"
            )

            if text.strip():
                documents.append({
                    "content": text,
                    "source": path.name,
                    "page": None
                })

        else:
            raise ValueError(
                "Unsupported file format. Use PDF or TXT."
            )

        return documents

    def chunk_text(
        self,
        text: str,
        chunk_size: int = 500,
        overlap: int = 50
    ) -> list[str]:

        if chunk_size <= 0:
            raise ValueError(
                "Chunk size must be greater than zero."
            )

        if overlap < 0 or overlap >= chunk_size:
            raise ValueError(
                "Overlap must be non-negative and smaller than chunk size."
            )

        words = text.split()

        chunks = []

        start = 0

        while start < len(words):

            end = start + chunk_size

            chunk = " ".join(words[start:end])

            chunks.append(chunk)

            start += chunk_size - overlap

        return chunks

    def process_document(
        self,
        file_path: str,
        chunk_size: int = 500,
        overlap: int = 50
    ) -> list[dict]:

        documents = self.load_document(file_path)

        processed_chunks = []

        for document in documents:

            chunks = self.chunk_text(
                document["content"],
                chunk_size,
                overlap
            )

            for index, chunk in enumerate(
                chunks, start=1
            ):

                processed_chunks.append({
                    "chunk_id": index,
                    "content": chunk,
                    "source": document["source"],
                    "page": document["page"]
                })

        return processed_chunks