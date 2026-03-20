import requests
import json
import os

# 1️⃣ API endpoint and model
OLLAMA_ENDPOINT = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3.2:3b"

# 2️⃣ Your 20 customer queries
queries = [
    "How do I track my order?",
    "My discount code isn't working.",
    "How can I change my shipping address?",
    "Where can I see my order history?",
    "How long does delivery take?",
    "How do I cancel my order?",
    "My payment failed but money was deducted.",
    "Do you offer international shipping?",
    "How can I return a product?",
    "When will my refund arrive?",
    "My package arrived damaged.",
    "Can I exchange an item?",
    "I received the wrong item.",
    "How do I contact customer support?",
    "How do I update my account information?",
    "Do you offer gift wrapping?",
    "How do I apply a coupon code?",
    "Can I preorder products?",
    "Is cash on delivery available?",
    "How do I reset my account password?"
]

# 3️⃣ Load prompt templates
def load_template(filename):
    with open(os.path.join("prompts", filename), "r", encoding="utf-8") as f:
        return f.read()

zero_template = load_template("zero_shot_template.txt")
one_template = load_template("one_shot_template.txt")

# 4️⃣ Function to query TinyLlama
def query_ollama(prompt):
    payload = {"model": MODEL_NAME, "prompt": prompt, "stream": False}
    try:
        response = requests.post(OLLAMA_ENDPOINT, json=payload)
        response.raise_for_status()
        return response.json().get("response", "").strip()
    except Exception as e:
        print("Error querying Ollama:", e)
        return "Error: Could not get a response from the model."

# 5️⃣ Open results file
os.makedirs("eval", exist_ok=True)
with open("eval/results.md", "w", encoding="utf-8") as results:
    results.write("|Query #|Customer Query|Prompting Method|Response|Relevance|Coherence|Helpfulness|\n")
    results.write("|---|---|---|---|---|---|---|\n")

    for i, query in enumerate(queries, start=1):
        print(f"\nProcessing Query #{i}: {query}")

        # Zero-Shot
        zero_prompt = zero_template.replace("{query}", query)
        zero_response = query_ollama(zero_prompt)
        results.write(f"|{i}|{query}|Zero-Shot|{zero_response}| | | |\n")
        print(f"Zero-Shot response saved.")

        # One-Shot
        one_prompt = one_template.replace("{query}", query)
        one_response = query_ollama(one_prompt)
        results.write(f"|{i}|{query}|One-Shot|{one_response}| | | |\n")
        print(f"One-Shot response saved.")

print("\n✅ All queries processed. Check eval/results.md for results.")