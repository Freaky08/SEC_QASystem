import streamlit as st
from utils.sec_query import fetch_filings
from utils.sec_extract import extract_full_filing_text
from utils.vectorstore import chunk_and_embed
from utils.qa_chain import build_qa_chain

st.set_page_config(page_title="SEC QA System", layout="wide")

st.title("SEC Filings QA System")

# Initialize session state for QA chain and flags
if "qa_chain" not in st.session_state:
    st.session_state.qa_chain = None
if "setup_complete" not in st.session_state:
    st.session_state.setup_complete = False

# Sidebar input
with st.sidebar:
    st.header("Selection")
    tickers = st.multiselect("Select Tickers", ["AAPL", "MSFT", "JPM", "GOOG", "TSLA"], default=["AAPL", "MSFT"])
    filing_types = st.multiselect("Select Filing Types", ["10-K", "10-Q", "8-K"], default=["10-K", "10-Q"])
    
    if st.button("Run QA Setup"):
        with st.spinner("Fetching filings..."):
            filings = fetch_filings(tickers, filing_types)

        with st.spinner("Extracting sections..."):
            sections = extract_full_filing_text(filings)

        with st.spinner("Chunking and embedding documents..."):
            vectorstore = chunk_and_embed(sections, save_path="faiss_index")

        with st.spinner("Building QA chain..."):
            st.session_state.qa_chain = build_qa_chain(vectorstore)

        st.session_state.setup_complete = True
        st.success("Setup complete! Ask your question below.")

# Show question input only after setup is done
if st.session_state.setup_complete and st.session_state.qa_chain:
    question = st.text_input("Ask a financial question based on SEC filings:")

    if question:
        with st.spinner("Searching..."):
            result = st.session_state.qa_chain({"query": question})

        st.subheader("Answer")
        st.markdown(result["result"])

        st.subheader("Sources")
        for doc in result["source_documents"]:
            meta = doc.metadata
            st.markdown(f"- **{meta['ticker']} | {meta['filing_type']} | {meta['date']}** [View Filing]({meta['url']})")
else:
    st.info("Use the sidebar to select tickers and run the QA setup.")
