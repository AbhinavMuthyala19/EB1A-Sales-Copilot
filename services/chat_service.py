import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# 🔹 In-memory chat history (per client)
chat_memory = {}

def chat_with_context(client_name, profile, pitch, user_query):

    # Initialize memory if not exists
    if client_name not in chat_memory:
        chat_memory[client_name] = []

    history = chat_memory[client_name]

    # 🔹 System context (VERY IMPORTANT)
    system_prompt = f"""
You are a sales assistant helping a sales representative.

Use the client profile and generated pitch to answer questions.
Be persuasive, clear, and consistent with the pitch.

Client Profile:
{profile}

Sales Pitch:
{pitch}
"""

    # 🔹 Build messages
    messages = [{"role": "system", "content": system_prompt}]

    # Add previous conversation (memory)
    for msg in history:
        messages.append(msg)

    # Add current user query
    messages.append({"role": "user", "content": user_query})

    # 🔹 Call LLM
    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=messages,
        temperature=0.5
    )

    answer = response.choices[0].message.content

    # 🔹 Save conversation
    history.append({"role": "user", "content": user_query})
    history.append({"role": "assistant", "content": answer})

    return answer