import json
from pathlib import Path
from groq import Groq

client = Groq()  

SYSTEM_PROMPT = Path("prompts/system_prompt.txt").read_text()

def analyze_lead(lead: dict) -> dict:
    user_message = f"""
Name: {lead['name']}
Email: {lead['email']}
Company: {lead['company']}
Job Title: {lead['job_title']}
Message: {lead['message']}
"""
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",   # free, fast model on Groq
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_message}
        ],
        temperature=0.3,
        max_tokens=512,
    )
    raw = response.choices[0].message.content.strip()
    try:
        result = json.loads(raw)
    except json.JSONDecodeError:
        start = raw.find("{")
        result = json.loads(raw[start:])
    return result