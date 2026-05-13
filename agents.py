import ollama
from prompts import AGENT_PROMPT_TEMPLATE

THINKER_AGENTS = [
    "Plato",
    "Aristotle",
    "Friedrich Nietzsche",
    "Yuval Noah Harari",
    "Carl Jung",
    "Sigmund Freud",
    "Albert Einstein",
    "Stephen Hawking",
    "Arthur Schopenhauer",
    "Leonardo da Vinci"
]

def run_agent(question, agent_name, model="gemma2:9b"):
    prompt = AGENT_PROMPT_TEMPLATE.format(
        agent_name=agent_name,
        question=question
    )

    response = ollama.chat(
        model=model,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]

def run_all_agents(question, model="gemma2:9b"):
    results = []

    for agent_name in THINKER_AGENTS:
        response = run_agent(
            question=question,
            agent_name=agent_name,
            model=model
        )

        results.append(
            {
                "agent": agent_name,
                "response": response
            }
        )

    return results