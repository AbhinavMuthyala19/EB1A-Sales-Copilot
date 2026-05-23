import json
import os
from openai import OpenAI
from dotenv import load_dotenv

# 🔹 Load .env
load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def filter_profile(profile):
    return {
        "name": profile.get("full_name", ""),
        "title": profile.get("current_title", ""),
        "company": profile.get("current_company", ""),
        "experience": profile.get("total_experience_yrs", ""),
        "skills": profile.get("top_skills", ""),
        "patents": profile.get("patents", ""),
        "publications": profile.get("publications", ""),
        "projects": profile.get("projects", ""),
        "honors": profile.get("honors", ""),
        "industry": profile.get("industry", ""),
        "qualification_status": profile.get("qualification_status", "")
    }

def generate_pitch(profile):

    # 🔹 Load optimized prompt
    with open("prompts/sales_prompt.txt", "r", encoding="utf-8") as f:
        system_prompt = f.read()

    # 🔹 Reduce token usage
    clean_profile = filter_profile(profile)

    user_prompt = f"""
    Prospect Data:
    {json.dumps(clean_profile, indent=2)}

    Generate the sales briefing strictly in the defined format.
    """

    response = client.chat.completions.create(
        model="gpt-4.1-mini",   # 💰 cheaper + fast (important)
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        temperature=0.4
    )

    return response.choices[0].message.content