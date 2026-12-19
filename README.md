# CrewAI Hello Agent

A minimal [CrewAI](https://docs.crewai.com/) example: one agent, one task, one crew, powered by Claude. It asks a "Researcher" agent to explain what an AI agent is in three sentences.

It's a good first script for checking that CrewAI and your Anthropic API key work before you build anything bigger.

## How it works

`app.py` wires up the four CrewAI building blocks:

| Piece | What it does here |
|-------|-------------------|
| `LLM` | Claude Sonnet 5.5 via the Anthropic API, capped at 1024 output tokens |
| `Agent` | A "Researcher" with a goal and backstory that shape its tone |
| `Task` | "Explain what an AI agent is in 3 short sentences." |
| `Crew` | Runs the agent on the task with `crew.kickoff()` |

## Requirements

- Python 3.10 to 3.13 (check the [CrewAI docs](https://docs.crewai.com/) for the currently supported range)
- An [Anthropic API key](https://console.anthropic.com/)

## Setup

```bash
git clone https://github.com/sidoncode/crewai-hello-agent.git
cd crewai-hello-agent

python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Set your API key, either as an environment variable:

```bash
export ANTHROPIC_API_KEY='your-key-here'
```

or in a `.env` file (copy `.env.example`; `.env` is git-ignored):

```bash
cp .env.example .env
set -a; source .env; set +a
```

## Run

```bash
python app.py
```

Example output:

```
An AI agent is a software system that can perceive its environment, make decisions,
and take actions on its own to achieve a specific goal. Unlike a simple chatbot that
only answers questions, an agent can plan steps, use tools (like search engines or
calculators), and adjust its approach based on the results. Think of it as a digital
assistant that doesn't just tell you how to do something, but actually goes and does
it for you.
```

## Customize

- **Change the question:** edit `description` and `expected_output` in the `Task`.
- **Change the personality:** edit `role`, `goal` and `backstory` on the `Agent`.
- **Change the model:** edit `model=` in `LLM(...)`, for example `anthropic/claude-haiku-4-5-20251001` for a cheaper, faster run.
- **Add more agents or tasks:** append them to the `agents=[...]` and `tasks=[...]` lists in `Crew`.

## Troubleshooting

- `ModuleNotFoundError: No module named 'crewai'`: activate your virtualenv and run `pip install -r requirements.txt`.
- Authentication errors: confirm `ANTHROPIC_API_KEY` is exported in the same shell you run `python app.py` from.

## Security

Never commit your API key. `.env` is in `.gitignore`; only `.env.example` (with a placeholder) is tracked.
