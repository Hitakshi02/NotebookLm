import os
import chromadb
from src.storage.paths import nb_root


def chroma_client(username, notebook_id):

    persist_dir = os.path.join(
        nb_root(username, notebook_id),
        "chroma"
    )

    return chromadb.Client(
        chromadb.config.Settings(
            persist_directory=persist_dir,
            anonymized_telemetry=False
        )
    )


def get_collection(username, notebook_id):

    client = chroma_client(username, notebook_id)

    return client.get_or_create_collection(
        name="notebook"
    )