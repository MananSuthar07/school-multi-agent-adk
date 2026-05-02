# 🏫 School Multi-Agent System v2 — Google ADK
### With Bonus Challenges: Geography, CS, Calculator & Google Search

## 📁 Structure

```
school_agent/
├── .env                              ← Your API key goes here
├── requirements.txt
└── multi_agent/
    ├── __init__.py
    ├── agent.py                      ← Root coordinator (6 agents + tools)
    ├── tools/
    │   ├── __init__.py
    │   └── calculator.py             ← 🆕 Bonus Level 2: Calculator tool
    └── sub_agents/
        ├── __init__.py
        ├── english.py
        ├── maths.py
        ├── science.py
        ├── history.py
        ├── geography.py              ← 🆕 Bonus Level 1
        └── computer_science.py      ← 🆕 Bonus Level 1
```

## ⚡ Setup & Run

### 1. Add your API key
Open `.env` and replace `your_gemini_api_key_here` with your real key from:
https://aistudio.google.com → Get API Key

### 2. Create virtual environment
```bash
python -m venv venv
source venv/bin/activate        # Mac/Linux
venv\Scripts\activate           # Windows
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the agent
```bash
cd multi_agent
adk web
```

### 5. Open browser
Go to: http://localhost:8000
Select: `school_coordinator`

## 💬 Try these prompts

### Core agents
- "What is the difference between a metaphor and a simile?"
- "Why did World War 1 start?"
- "How does photosynthesis work?"

### 🆕 Geography Agent
- "What is the capital of Brazil?"
- "What are the major climate zones on Earth?"

### 🆕 Computer Science Agent
- "What is a binary search algorithm?"
- "Can you explain what a for loop does in Python?"

### 🆕 Calculator Tool
- "What is 25% of 340?"
- "Solve 2 to the power of 10"

### 🆕 Google Search Tool
- "What is the latest news in AI?"
- "Who won the most recent FIFA World Cup?"

### 🆕 Memory (conversation history)
- Ask a question, then follow up with "Can you explain that again differently?"
- The coordinator remembers your full conversation!

## ✅ Bonus Challenges Completed
- [x] Level 1 — Geography Agent
- [x] Level 1 — Computer Science Agent
- [x] Level 2 — Memory (via ADK InMemorySessionService)
- [x] Level 2 — Tool usage: Calculator + Google Search
