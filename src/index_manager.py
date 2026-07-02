from pathlib import Path
from llama_index.core import (
    Settings,
    VectorStoreIndex,
    StorageContext,
    load_index_from_storage,
    SimpleDirectoryReader,
)
from .config import DOCS_DIR,PERSIST_DIR,OPENAI_API_KEY



def load_or_create_index():
    storage_path = Path(PERSIST_DIR)

    if storage_path.exists() and any(storage_path.iterdir()):
        storage_context = StorageContext.from_defaults(
            persist_dir=PERSIST_DIR
        )
        return load_index_from_storage(storage_context)

    documents = SimpleDirectoryReader(DOCS_DIR).load_data()

    if not documents:
        return None

    idx = VectorStoreIndex.from_documents(documents)
    idx.storage_context.persist(persist_dir=PERSIST_DIR)
    return idx

def rebuild_index():
    documents = SimpleDirectoryReader(DOCS_DIR).load_data()

    if not documents:
        return None

    idx = VectorStoreIndex.from_documents(documents)
    idx.storage_context.persist(persist_dir=PERSIST_DIR)
    return idx
