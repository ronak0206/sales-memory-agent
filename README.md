# Sales Memory Agent

A sales AI agent that remembers every objection from past calls and drafts personalized follow-up emails using Hindsight memory and Groq AI.

## What It Does

Most sales tools forget everything between calls. This agent doesn't.

- Remembers every objection a prospect raised across all past calls
- Drafts personalized follow-up emails that directly address those objections
- Memory persists across sessions using Hindsight
- Runs on fast, free AI models via Groq

## Demo

**Without memory:** Generic follow-up emails that ignore past conversations.

**With Hindsight memory:** Personalized emails that say "I know you mentioned budget was tight last quarter, here's how we can work with that."

## Tech Stack

- [Hindsight](https://hindsight.vectorize.io/) — Agent memory that persists across sessions
- [Groq](https://groq.com/) — Fast, free AI model inference
- Python 3

## Setup

**1. Clone the repo:**
```bash
git clone https://github.com/ronak0206/sales-memory-agent.git
cd sales-memory-agent
```

**2. Install dependencies:**
```bash
pip3 install groq hindsight-client python-dotenv requests certifi
```

**3. Set up your environment:**
```bash
cp .env.example .env
```

Edit `.env` with your real API keys:
- Get Hindsight API key: https://ui.hindsight.vectorize.io
- Get Groq API key: https://console.groq.com

**4. Run the agent:**
```bash
python3 src/agent.py
```

## How It Works

1. Sales rep logs objections after each call
2. Hindsight stores them in persistent memory
3. Before next call, agent recalls all past objections
4. Groq drafts a personalized follow-up addressing each one

## Example Output