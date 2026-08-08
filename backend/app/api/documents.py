from pathlib import Path

from fastapi import APIRouter, File, UploadFile

from app.schemas.document import UploadResponse
from app.services.chunking_service import ChunkingService
from app.services.pdf_service import PDFService
from app.services.embedding_service import EmbeddingService
from app.services.vector_store import VectorStore

router = APIRouter(
    prefix="/documents",
    tags=["Documents"],
)

UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)


@router.post("/upload", response_model=UploadResponse)
async def upload_document(file: UploadFile = File(...)):
    file_path = UPLOAD_DIR / file.filename

    with open(file_path, "wb") as buffer:
        buffer.write(await file.read())

    text = PDFService.extract_text(str(file_path))

    chunks = ChunkingService.chunk_text(text)
    embedding_service = EmbeddingService()
    embeddings = embedding_service.embed_documents(chunks)

    vector_store = VectorStore()

    vector_store.add_embeddings(
        embeddings=embeddings,
        filename=file.filename,
        chunks=chunks,
    )

    print(
        f"""
    📄 Uploaded:
    {file.filename}

    🧩 Chunks:
    {len(chunks)}

    🧠 Embeddings:
    {len(embeddings)}

    ✅ Indexed Successfully
    """
    )

    return UploadResponse(
        filename=file.filename,
        chunks=len(chunks),
        message="Document uploaded successfully.",
    )


@router.get("/")
async def get_documents():
    vector_store = VectorStore()

    documents = list(
        dict.fromkeys(
            item["document"] for item in vector_store.metadata if "document" in item
        )
    )

    return documents
