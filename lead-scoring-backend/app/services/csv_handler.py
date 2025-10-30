import os
import pandas as pd
from fastapi import UploadFile
from typing import List, Dict

DATA_DIR = os.path.join(os.path.dirname(__file__), '..', 'data')
os.makedirs(DATA_DIR, exist_ok=True)
LEADS_CSV = os.path.join(DATA_DIR, 'leads.csv')
RESULTS_CSV = os.path.join(DATA_DIR, 'results.csv')

def save_leads_csv(upload_file: UploadFile) -> int:
    content = upload_file.file.read()
    with open(LEADS_CSV, 'wb') as f:
        f.write(content)
    df = pd.read_csv(LEADS_CSV)
    return len(df)

def load_saved_leads() -> List[Dict]:
    df = pd.read_csv(LEADS_CSV)
    df = df.rename(columns=lambda c: c.strip().lower())
    expected = ['name','role','company','industry','location','linkedin_bio']
    for col in expected:
        if col not in df.columns:
            df[col] = ''
    df = df[expected].fillna('')
    return df.to_dict(orient='records')

def export_results_csv(results) -> str:
    df = pd.DataFrame(results)
    df.to_csv(RESULTS_CSV, index=False)
    return RESULTS_CSV
