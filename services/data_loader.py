import pandas as pd

def load_profiles(file_path="data/leads.xlsx"):
    # Load Excel
    df = pd.read_excel(file_path, engine="openpyxl")

    # Replace NaN with empty string (important for LLM input)
    df = df.fillna("")

    # Convert to list of dicts
    profiles = df.to_dict(orient="records")

    # Create name → profile mapping
    profile_map = {}

    for profile in profiles:
        name = profile.get("full_name", "").strip()

        # Skip empty names
        if not name:
            continue

        profile_map[name] = profile

    return profile_map