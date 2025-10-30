from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
import os
from .models import OfferIn
from .services.csv_handler import save_leads_csv, load_saved_leads, export_results_csv
from .services.rule_engine import rule_score_for_lead
from .services.ai_engine import ai_score_for_lead

app = FastAPI(title="Lead Scoring Backend")

app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_credentials=True, allow_methods=["*"], allow_headers=["*"])

STORE = {"offer": None, "leads": [], "results": []}

@app.post("/offer")
async def post_offer(offer: OfferIn):
    STORE['offer'] = offer.dict()
    return {"message": "Offer saved successfully."}

@app.post("/leads/upload")
async def upload_leads(file: UploadFile = File(...)):
    if not file.filename.lower().endswith('.csv'):
        raise HTTPException(status_code=400, detail="Only CSV files are supported.")
    count = save_leads_csv(file)
    STORE['leads'] = load_saved_leads()
    return {"message": "Leads uploaded successfully.", "count": count}

@app.post("/score")
async def run_scoring():
    if STORE['offer'] is None:
        raise HTTPException(status_code=400, detail="No offer configured. POST /offer first.")
    results = []
    for lead in STORE['leads']:
        rule_points, rule_reasons = rule_score_for_lead(lead, STORE['offer'])
        ai_label, ai_reason, ai_points = ai_score_for_lead(lead, STORE['offer'])
        total = rule_points + ai_points
        if total < 0: total = 0
        if total > 100: total = 100
        results.append({
            "name": lead.get('name'),
            "role": lead.get('role'),
            "company": lead.get('company'),
            "intent": ai_label,
            "score": total,
            "reasoning": f"{'; '.join(rule_reasons)} | AI: {ai_reason}"
        })
    STORE['results'] = results
    return {"message": "Scoring complete", "total": len(results)}

@app.get("/results")
async def get_results():
    return STORE['results']

@app.get("/export")
async def export_results():
    if not STORE['results']:
        raise HTTPException(status_code=404, detail="No results to export.")
    path = export_results_csv(STORE['results'])
    return FileResponse(path, filename=os.path.basename(path))
