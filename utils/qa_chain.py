from langchain_together import ChatTogether
from langchain.chains import RetrievalQA
from langchain.prompts import PromptTemplate
from config.config import TOGETHER_API_KEY

def build_qa_chain(vectorstore):
    llm = ChatTogether(
        model="mistralai/Mixtral-8x7B-Instruct-v0.1",
        temperature=0.3,
        top_p=0.9,
        together_api_key=TOGETHER_API_KEY
    )

    retriever = vectorstore.as_retriever(search_kwargs={"k": 4})

    prompt = PromptTemplate(
        input_variables=["context", "question"],
        template="""
You are a professional financial analyst tasked with answering questions based on official SEC filings such as 10-K, 10-Q, and 8-K forms.

Use only the information provided in the context below. Base your answer solely on the factual content and avoid speculation or unsupported assumptions.

When relevant, include metadata such as the company ticker, form type (e.g., 10-K), and filing date to support your answer.

Be concise, accurate, and cite the sections your answer is based on if clear.

Context:
{context}

Question: {question}

Answer:

Note: Give answer in clear points.
"""
    )

    qa = RetrievalQA.from_chain_type(
        llm=llm,
        retriever=retriever,
        chain_type="stuff",
        return_source_documents=True,
        chain_type_kwargs={"prompt": prompt}
    )

    return qa
