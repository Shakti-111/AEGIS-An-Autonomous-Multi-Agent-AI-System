from pathlib import Path
from pypdf import PdfReader
from sentence_transformers import SentenceTransformer


class KnowledgeAgent:
    """
    Knowledge Agent responsible for:
    1. Loading PDF and TXT documents.
    2. Extracting document text.
    3. Dividing text into smaller chunks.
    4. Generating semantic embeddings.
    """

    def __init__(self):
        self.model = None

    # -----------------------------------------
    # 1. DOCUMENT LOADING
    # -----------------------------------------

    def load_document(self, file_path: str) -> list[dict]:

        path = Path(file_path)

        if not path.exists():
            raise FileNotFoundError(
                f"Document not found: {file_path}"
            )

        documents = []

        # PDF document extraction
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

        # TXT document extraction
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

    # -----------------------------------------
    # 2. TEXT CHUNKING
    # -----------------------------------------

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
                "Overlap must be non-negative "
                "and smaller than chunk size."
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

    # -----------------------------------------
    # 3. DOCUMENT PROCESSING
    # -----------------------------------------

    def process_document(
        self,
        file_path: str,
        chunk_size: int = 500,
        overlap: int = 50
    ) -> list[dict]:

        documents = self.load_document(file_path)

        processed_chunks = []

        chunk_id = 1

        for document in documents:

            chunks = self.chunk_text(
                document["content"],
                chunk_size,
                overlap
            )

            for chunk in chunks:

                processed_chunks.append({

                    "chunk_id": chunk_id,
                    "content": chunk,
                    "source": document["source"],
                    "page": document["page"]

                })

                chunk_id += 1

        return processed_chunks

    # -----------------------------------------
    # 4. EMBEDDING GENERATION
    # -----------------------------------------

    def generate_embeddings(
        self,
        chunks: list[dict]
    ) -> list[dict]:

        if not chunks:
            return []

        # Load model only once per agent instance
        if self.model is None:

            print("\nLoading embedding model...")

            self.model = SentenceTransformer(
                "sentence-transformers/all-MiniLM-L6-v2",
                device="cpu"
            )

        texts = [
            chunk["content"]
            for chunk in chunks
        ]

        print("\nGenerating embeddings...")

        embeddings = self.model.encode(
            texts,
            batch_size=8,
            show_progress_bar=True,
            convert_to_numpy=True,
            normalize_embeddings=True
        )

        embedded_chunks = []

        for chunk, embedding in zip(
            chunks, embeddings
        ):

            embedded_chunks.append({

                **chunk,

                "embedding": embedding.tolist()

            })

        return embedded_chunks