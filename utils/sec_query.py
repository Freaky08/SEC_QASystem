from sec_api import QueryApi
from config.config import SEC_API_KEY

queryApi = QueryApi(api_key=SEC_API_KEY)

def fetch_filings(tickers, filing_types, limit=5):
    all_filings = []
    for ticker in tickers:
        query = {
            "query": {
                "query_string": {
                    "query": f"ticker:{ticker} AND formType:({' OR '.join(filing_types)})"
                }
            },
            "from": "0",
            "size": limit,
            "sort": [{"filedAt": {"order": "desc"}}]
        }
        results = queryApi.get_filings(query)
        all_filings.extend([
            {**f, "ticker": ticker} for f in results["filings"]
        ])
    return all_filings
