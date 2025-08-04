from sec_api import ExtractorApi
from config.config import SEC_API_KEY
from tqdm import tqdm

extractorApi = ExtractorApi(api_key=SEC_API_KEY)

def get_supported_sections(form_type):
    if form_type == "10-K":
        return ["7"]
    elif form_type == "10-Q":
        return ["part1item2"]
    elif form_type == "8-K":
        return ["2-2"]
    return None

def extract_full_filing_text(filings):
    extracted_sections = []
    for f in tqdm(filings):
        form_type = f["formType"]
        ticker = f["ticker"]
        section_codes = get_supported_sections(form_type)
        if not section_codes:
            print(f"Unsupported form type: {form_type} for {ticker}")
            continue

        combined_text = ""
        for section in section_codes:
            try:
                text = extractorApi.get_section(
                    filing_url=f["linkToFilingDetails"],
                    section=section,
                    return_type="text"
                )
                combined_text += f"\n\n[SECTION: {section}]\n{text}"
            except Exception as e:
                print(f"Failed to fetch section {section} for {ticker}: {e}")

        if combined_text.strip():
            extracted_sections.append({
                "text": combined_text,
                "ticker": ticker,
                "filing_type": form_type,
                "date": f["filedAt"],
                "url": f["linkToFilingDetails"]
            })

    return extracted_sections
