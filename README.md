# Multi-Agent Reasoning System
<br>
<img width="2252" height="1229" alt="image" src="https://github.com/user-attachments/assets/7825ce48-5e67-46f5-b3c6-be8fef77e9ce" />
<br>
<br>

Explore questions about life through the perspectives of great minds.

A multi-agent AI reasoning system built with Python, Streamlit, Ollama and Gemma.

Instead of generating a single AI answer, the system creates multiple independent reasoning agents inspired by influential minds.

Each agent approaches the same question from a different intellectual perspective.  
Then:

- a moderator compares the arguments,
- a critic evaluates weaknesses and practicality,
- and a synthesizer produces the final structured response.

The goal is not longer answers.  
The goal is **better reasoning**.

---

## Why Multi-Agent Reasoning?

A standard AI prompt usually generates one dominant answer.  
Even when asked to “consider multiple perspectives,” the model still tends to collapse ideas into a single narrative too early.

This system separates the reasoning process into **multiple independent agents**.  
10 agents generate independent perspectives.  
1 moderator compares the arguments.  
1 critic evaluates weaknesses and practicality.  
1 synthesizer produces the final structured response.


## System Architecture

```text
User Question
      ↓
10 Thinker Agents
      ↓
Moderator Agent
      ↓
Critic Agent
      ↓
Synthesizer Agent
      ↓
Final Structured Answer
```
<br>

This creates:

- more balanced reasoning,
- less shallow or one-sided outputs,
- built-in critique and evaluation,
- and more structured responses for complex questions.


## Thinker Agents

The system currently includes 10 reasoning agents inspired by:

- Plato
- Aristotle
- Friedrich Nietzsche
- Yuval Noah Harari
- Carl Jung
- Sigmund Freud
- Albert Einstein
- Stephen Hawking
- Arthur Schopenhauer
- Leonardo da Vinci

The agents do not pretend to be the real historical figures. **The system uses their general intellectual styles and reasoning patterns to create different perspectives during analysis.**


---

## Example Question

> What is the biggest mistake modern people make?

---
## Screenshots

### Home Screen

![Home](screenshots/01-home.png)

### Agent Responses

![Agents](screenshots/02-agent-responses.png)

### Final Structured Answer

![Final](screenshots/03-final-answer.png)

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/dcanguven/multi-ai-agent-reasoning.git
cd multi-ai-agent-reasoning
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Install Ollama

macOS / Linux:

```bash
curl -fsSL https://ollama.com/install.sh | sh
```

Windows:

Download from:

https://ollama.com/download


### 4. Pull the model

```bash
ollama pull gemma2:9b
```

### 5. Start Ollama

```bash
ollama serve
```

### 6. Run the application

```bash
streamlit run app.py
```

---

## Tech Stack

- Python
- Streamlit
- Ollama
- Gemma 2

---

## Project Structure

```text
multi-ai-agent-reasoning/
├── agents.py
├── app.py
├── config.py
├── critic.py
├── moderator.py
├── prompts.py
├── synthesizer.py
├── requirements.txt
├── README.md
├── screenshots/
└── outputs/
```

---

