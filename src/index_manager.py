from pathlib import Path
import shutil
import os

from dotenv import load_dotenv

from llama_index.core import (
    Settings,
    VectorStoreIndex,
    StorageContext,
    load_index_from_storage,
    SimpleDirectoryReader,
)

from llama_index.core.node_parser import SentenceSplitter

from llama_index.llms.openai import OpenAI
from llama_index.embeddings.openai import OpenAIEmbedding

from .config import (
    DOCS_DIR,
    PERSIST_DIR,
    OPENAI_API_KEY,
)

# --------------------------------------------------
# Load Environment
# --------------------------------------------------

load_dotenv()

# --------------------------------------------------
# Global LlamaIndex Settings
# --------------------------------------------------

Settings.llm = OpenAI(
    model="gpt-4o-mini",
    api_key=OPENAI_API_KEY,
    temperature=0
)

Settings.embed_model = OpenAIEmbedding(
    model="text-embedding-3-small",
    api_key=OPENAI_API_KEY
)

Settings.text_splitter = SentenceSplitter(
    chunk_size=700,
    chunk_overlap=100
)

# --------------------------------------------------
# Create or Load Index
# --------------------------------------------------

def load_or_create_index():

    storage_path = Path(PERSIST_DIR)

    # ----------------------------------------------
    # Load Existing Index
    # ----------------------------------------------

    if storage_path.exists() and any(storage_path.iterdir()):

        print("Loading existing index...")

        storage_context = StorageContext.from_defaults(
            persist_dir=PERSIST_DIR
        )

        return load_index_from_storage(storage_context)

    # ----------------------------------------------
    # Read PDF Documents
    # ----------------------------------------------

    documents = SimpleDirectoryReader(
        DOCS_DIR,
        required_exts=[".pdf"]      # <<<<<< CHANGE
    ).load_data()

    # ----------------------------------------------
    # Remove Empty Documents
    # ----------------------------------------------

    documents = [
        doc
        for doc in documents
        if doc.text.strip()
    ]                                # <<<<<< CHANGE

    if not documents:

        print("No valid documents found.")

        return None

    # ----------------------------------------------
    # Add Metadata
    # ----------------------------------------------

    for doc in documents:

        doc.metadata.update(

            {
                "source": doc.metadata.get("file_name"),

                "category": "LIC",

                "document_type": "Brochere",

               "language":"English",

                "verion": "20226",
           }

        )

    # ----------------------------------------------
    # Build Vector Index
    # ----------------------------------------------

    index = VectorStoreIndex.from_documents(
        documents
    )

    # ----------------------------------------------
    # Persist
    # ----------------------------------------------

    index.storage_context.persist(
        persist_dir=PERSIST_DIR
    )

    print("Index created successfully.")

    return index

# --------------------------------------------------
# Rebuild Index
# --------------------------------------------------

def rebuild_index():

    storage_path = Path(PERSIST_DIR)

    if storage_path.exists():

        shutil.rmtree(PERSIST_DIR)

    return load_or_create_index()