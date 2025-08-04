import os
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.embeddings import HuggingFaceEmbeddings
from langchain.vectorstores import FAISS

def chunk_and_embed(docs, save_path="faiss_index"):
    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    all_chunks = []

    for doc in docs:
        chunks = splitter.create_documents(
            [doc["text"]],
            metadatas=[{
                "ticker": doc["ticker"],
                "filing_type": doc["filing_type"],
                "date": doc["date"],
                "url": doc["url"]
            }]
        )
        all_chunks.extend(chunks)

    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    vectorstore = FAISS.from_documents(all_chunks, embedding=embeddings)

    if not os.path.exists(save_path):
        os.makedirs(save_path)
    vectorstore.save_local(save_path)

    return vectorstore
