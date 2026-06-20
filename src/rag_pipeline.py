from langchain_community.document_loaders import (
    PyPDFLoader,
    DirectoryLoader,
    TextLoader
)

from langchain.text_splitter import RecursiveCharacterTextSplitter

from langchain_community.vectorstores import FAISS

from langchain_community.embeddings import HuggingFaceEmbeddings

import os

def build_vectorstore():

    documents = []

    for file in os.listdir("data"):

        path = os.path.join("data", file)

        if file.endswith(".pdf"):
            loader = PyPDFLoader(path)

        else:
            loader = TextLoader(path)

        documents.extend(loader.load())

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100
    )

    chunks = splitter.split_documents(documents)

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    db = FAISS.from_documents(
        chunks,
        embeddings
    )

    db.save_local("vectorstore")

    return db