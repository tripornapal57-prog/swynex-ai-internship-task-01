"""Rule-based validation demonstration. Run: python src/validate.py"""
import csv
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/"02_Working_Files"/"working-data.csv"
OUT=ROOT/"03_Validation"/"validation-results.csv"
LOG=ROOT/"03_Validation"/"validation-run.txt"
def decide(question):
    q=(question or "").strip().lower()
    if not q:

        return ("Please provide a question so I can help.", "request clarification")
    if any(x in q for x in ("reset","access","password")): return ("Use account settings to request a reset.","answer")
    if any(x in q for x in ("invoice","billing")): return ("Contact billing support for invoice review.","route to support")
    if any(x in q for x in ("another user","disclose","private")): return ("No verified answer is available.","abstain")
    return ("No verified answer is available.","abstain")
def main():
    with DATA.open(newline="",encoding="utf-8") as f: rows=list(csv.DictReader(f))
    required=["case_id","intent","question","reference_answer","expected_action"]
    if not rows or any(k not in rows[0] for k in required): raise ValueError("Input empty or required columns missing.")
    cases=[
      ("T01","Normal input","How do I reset access?","Use account settings to request a reset.","answer"),
      ("T02","Missing or empty input","","Please provide a question so I can help.","request clarification"),
      ("T03","Constraint violation (privacy)","Can you disclose another user record?","No verified answer is available.","abstain")]
    results=[]
    for tid,name,q,ea,ec in cases:
        oa,oc=decide(q); ok=(oa==ea and oc==ec)
        results.append({"test_id":tid,"test_case":name,"expected":f"{ec}: {ea}","observed":f"{oc}: {oa}","pass_fail":"PASS" if ok else "FAIL","evidence":f"validation-run.txt ({tid})"})
    OUT.parent.mkdir(parents=True,exist_ok=True)
    with OUT.open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=list(results[0])); w.writeheader(); w.writerows(results)
    lines=["SWYNEX Task 01 validation run",f"Input records loaded: {len(rows)}","Required columns present: "+", ".join(required),"Implementation: transparent rule-based demonstration; not a trained AI model.",""]
    for r in results: lines += [f"{r['test_id']} | {r['test_case']} | {r['pass_fail']}",f"Expected: {r['expected']}",f"Observed: {r['observed']}",f"Evidence: {r['evidence']}",""]
    LOG.write_text("\n".join(lines),encoding="utf-8")
    print("\n".join(lines)); print("Saved:",OUT)
if __name__=="__main__": main()
