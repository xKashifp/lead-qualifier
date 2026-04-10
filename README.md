# SalesSignal - AI Lead Qualification System

1. You drop a CSV of leads into the `data/` folder
2. The AI reads each lead's job title, company, and message
3. Every lead gets a score, industry tag, business need, and recommended action
4. Results are saved to a database and exported as a visual HTML report
5. High-score leads get a direct call button — one click to dial

---


---

## Setup Instructions

### 1. Clone the repository

```bash
git clone https://github.com/xKashifp/salessignal.git
cd salessignal
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Get a free Groq API key

- Go to https://console.groq.com
- Sign up for free — no credit card needed
- Navigate to API Keys and create a new key

### 4. Configure your environment

Create a `.env` file in the root folder:

GROQ_API_KEY=your_groq_api_key_here

### 5. Add your leads

Edit `data/leads.csv` — required columns:

name, email, company, job_title, message, phone

### 6. Run the pipeline

```bash
python main.py
```

---

## Output

**Terminal** — live progress as each lead is processed:

[pipeline] Analyzing 1/25: Sarah Johnson...
→ Score: 85 | Schedule demo call
[pipeline] Analyzing 2/25: James Patel...
→ Score: 72 | Schedule demo call
...
[pipeline] Done. 25 leads processed.


**HTML Report** — open `output/report.html` in any browser:
- Leads ranked by score, color coded green / amber / red
- Each card shows industry, business need, AI reasoning
- Action buttons: Call, Send Case Study, Add to Nurture, Disqualify

**SQLite Database** — `data/leads_results.db` — fully queryable

**CSV Export** — `output/results.csv` — import into Excel, Google Sheets, or any CRM

---

## AI Prompt Design

The system prompt in `prompts/system_prompt.txt` scores each lead based on:

| Signal | What the AI looks for |
|---|---|
| Job seniority | CTO, CEO, VP, Director score higher than interns or unknown roles |
| Company size | Team size, number of locations, scale of operations |
| Budget signals | Words like "budget approved", "ready to sign", "evaluating vendors" |
| Urgency | "urgently", "immediately", "this quarter", "deadline" |
| Business fit | Specific pain point vs vague curiosity |

The model returns structured JSON every time — no parsing guesswork.

---

## Tech Stack

| Component | Tool |
|---|---|
| Language | Python 3.10+ |
| LLM | Groq API — LLaMA 3.1 8B Instant (free tier) |
| Storage | SQLite — zero setup, file-based |
| Output | HTML report + CSV export |

---

## Evaluation Criteria Coverage

| Criteria | Implementation |
|---|---|
| Python coding skills | Modular src/ package, clean separation of concerns across 5 files |
| AI prompt design | Structured JSON prompt with explicit multi-factor scoring criteria |
| Automation workflow | pipeline.py runs end-to-end with zero manual steps |
| Code structure & clarity | Each file has one job, named clearly, documented inline |

---

## Requirements

python-dotenv>=1.0.0
groq

---

## Author

Built by Kashif — submitted as part of the AI Lead Qualification Automation assessment.
'@

# Update remote URL
git remote set-url origin https://github.com/xKashifp/salessignal.git

# Stage, commit and push everything
git add .
git commit -m "Rebrand to SalesSignal + final README"
git push

Write-Host ""
Write-Host "Done! Repo live at https://github.com/xKashifp/salessignal"

