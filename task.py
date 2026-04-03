import re
import json
from bs4 import BeautifulSoup


def extract_guideline_info(html_str):
    soup = BeautifulSoup(html_str, "html.parser")
    txt = soup.get_text(" ", strip=True)

    proc_match = re.search(r"CPT code (\d{5})", txt)
    primary_cpt = proc_match.group(1) if proc_match else None

    icd_codes = []
    tbl = soup.find("table")
    if tbl:
        rows = tbl.find_all("tr")[1:]
        for r in rows:
            td = r.find("td")
            if td:
                icd_codes.append(td.get_text(strip=True))

    for s, e in re.findall(r"(M\d+\.\d+)\s+through\s+(M\d+\.\d+)", txt):
        icd_codes.append(f"{s}-{e}")

    cpt_refs = []
    for hit in re.finditer(r"CPT\s+([\d]{4,5}(?:\s*,\s*[\d]{4,5})*)", txt):
        for code in re.findall(r"\d{4,5}", hit.group(1)):
            if code != primary_cpt and code not in cpt_refs:
                cpt_refs.append(code)

    needs_auth = bool(re.search(r"prior authorization is\s+required", txt, re.IGNORECASE))

    auth_info = None
    if needs_auth:
        for p in soup.find_all("p"):
            if "prior authorization" in p.get_text(" ").lower():
                auth_info = re.sub(r"\s+", " ", p.get_text(" ", strip=True))
                break

    return {
        "guideline_procedure": primary_cpt,
        "icd10_codes": icd_codes,
        "referenced_cpt_codes": cpt_refs,
        "auth_required": needs_auth,
        "auth_details": auth_info,
    }


if __name__ == "__main__":
    with open("data.html") as f:
        raw_html = f.read()

    out = extract_guideline_info(raw_html)
    print(json.dumps(out, indent=2))
