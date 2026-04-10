import time
from .csv_loader import load_leads
from .analyzer import analyze_lead
from .storage import init_db, save_lead

def run(csv_path: str):
    init_db()
    leads = load_leads(csv_path)
    for i, lead in enumerate(leads, 1):
        print(f"[pipeline] Analyzing {i}/{len(leads)}: {lead['name']}...")
        analysis = analyze_lead(lead)
        save_lead(lead, analysis)
        print(f"  → Score: {analysis['lead_score']} | {analysis['recommended_action']}")
        time.sleep(0.5)  # gentle rate limiting
    print(f"[pipeline] Done. {len(leads)} leads processed.")