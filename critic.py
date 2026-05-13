import ollama
from prompts import CRITIC_PROMPT_TEMPLATE

def build_agent_text(agent_results):
    return "\n\n".join(
        [
            f"{item['agent']}:\n{item['response']}"
            for item in agent_results
        ]
    )

def run_critic(question, agent_results, moderator_response, model="gemma2:9b"):
    agent_text = build_agent_text(agent_results)

    prompt = CRITIC_PROMPT_TEMPLATE.format(
        question=question,
        agent_text=agent_text,
        moderator_response=moderator_response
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