import ollama
from prompts import MODERATOR_PROMPT_TEMPLATE

def build_debate_text(agent_results):
    return "\n\n".join(
        [
            f"{item['agent']}:\n{item['response']}"
            for item in agent_results
        ]
    )

def run_moderator(question, agent_results, model="gemma2:9b"):
    debate_text = build_debate_text(agent_results)

    prompt = MODERATOR_PROMPT_TEMPLATE.format(
        question=question,
        debate_text=debate_text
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