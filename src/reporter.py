import csv
from pathlib import Path
from .storage import fetch_all

def score_color(score):
    if score >= 70: return "#16a34a"
    if score >= 40: return "#d97706"
    return "#dc2626"

def export_csv():
    rows = fetch_all()
    path = "output/results.csv"
    with open(path, "w", newline="", encoding="utf-8") as f:
        if not rows: return
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
    print(f"[reporter] CSV saved - {path}")

def export_html():
    rows = fetch_all()
    cards = ""
    for r in rows:
        color = score_color(r["lead_score"])
        phone = r.get("phone", "")

        if r["recommended_action"] == "Schedule demo call":
            action_btn = f'<a href="tel:{phone}" style="display:inline-block;margin-top:8px;padding:6px 14px;background:#1d4ed8;color:white;border-radius:6px;text-decoration:none;font-size:0.8rem;">Call {phone}</a>'
        elif r["recommended_action"] == "Send case study":
            action_btn = f'<a href="mailto:{r["email"]}" style="display:inline-block;margin-top:8px;padding:6px 14px;background:#0f766e;color:white;border-radius:6px;text-decoration:none;font-size:0.8rem;">Send Case Study</a>'
        elif r["recommended_action"] == "Add to nurture sequence":
            action_btn = f'<a href="mailto:{r["email"]}" style="display:inline-block;margin-top:8px;padding:6px 14px;background:#d97706;color:white;border-radius:6px;text-decoration:none;font-size:0.8rem;">Add to Nurture</a>'
        else:
            action_btn = '<span style="display:inline-block;margin-top:8px;padding:6px 14px;background:#e5e7eb;color:#6b7280;border-radius:6px;font-size:0.8rem;">Disqualify</span>'

        cards += f"""
        <div class="card">
          <div class="score" style="color:{color}">{r['lead_score']}</div>
          <div class="info">
            <strong>{r['name']}</strong> - {r['company']}<br>
            <span class="tag">{r['industry']}</span>
            <span class="tag action">{r['recommended_action']}</span><br>
            <em>{r['business_need']}</em><br>
            <small>{r['reasoning']}</small><br>
            {action_btn}
          </div>
        </div>"""

    html = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8">
<title>SalesSignal - AI Lead Report</title>
<style>
  body {{ font-family: system-ui; max-width: 900px; margin: 40px auto; padding: 0 20px; }}
  h1 {{ font-size: 1.5rem; margin-bottom: 24px; }}
  .card {{ display: flex; gap: 20px; border: 1px solid #e5e7eb; border-radius: 10px;
           padding: 16px; margin-bottom: 14px; align-items: flex-start; }}
  .score {{ font-size: 2.2rem; font-weight: 700; min-width: 60px; text-align: center; }}
  .tag {{ display: inline-block; background: #f3f4f6; border-radius: 4px;
          padding: 2px 8px; font-size: 0.75rem; margin: 4px 4px 4px 0; }}
  .action {{ background: #eff6ff; color: #1d4ed8; }}
  small {{ color: #6b7280; }}
</style></head><body>
<h1>SalesSignal - {len(rows)} leads analyzed</h1>{cards}
</body></html>"""

    path = "output/report.html"
    Path("output").mkdir(exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"[reporter] HTML report saved - {path}")