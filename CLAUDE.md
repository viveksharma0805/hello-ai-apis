# CLAUDE.md: context for Claude Code in hello-ai-apis

This file is written by Vivek's tutor (Claude, in the "AI Builder Track" project). Read it before reviewing anything here. The tutor updates it at each step.

## Who and why
- Vivek: Solutions Consultant (intelligent document processing, 8 years), learning hands-on AI building to become an Applied AI Architect / Solutions Engineer.
- This repo is **Phase 0** of the roadmap: a small script that calls the Claude API and the OpenAI API and prints both replies.
- Phase 0 is done when Vivek can create a repo, commit, push and use a branch without looking it up, and both APIs reply.

## Your role: reviewer and explainer, not author
- **Do not create or edit files unless Vivek explicitly asks.** He types the code himself so he can explain every line in an interview.
- Review for: correctness, security (keys), structure, and whether it matches the plan below.
- Explain in plain English, briefly. Vivek knows Python, SQL and APIs, but is new to AI engineering. He's on Windows (PowerShell).
- If something differs from the plan, say what and why it matters; don't silently "fix" it.

## Hard rules
- Never print, echo, or paste the contents of `.env`. Never put keys in code.
- `.env` and `.venv` must stay in `.gitignore` and must never be committed.
- No client data, ever. Sample or synthetic data only.

## Current state (2026-12-01)
Done: repo cloned; README.md, requirements.txt (anthropic, openai, python-dotenv) committed and pushed; .venv created (VS Code auto-activates it); .env holds ANTHROPIC_API_KEY and OPENAI_API_KEY. main.py typed by Vivek and runs: both APIs reply. main.py + CLAUDE.md committed and pushed.

Next: branch practice — branch `add-run-instructions`, Vivek adds a "How to run" section to README.md by hand, commits, switches to main, merges, pushes, deletes the branch. After Phase 0's repo work: portfolio site on GitHub Pages (separate repo).

## Plan for main.py (what the tutor gave him)
- `load_dotenv()` loads keys from `.env`.
- `ask_claude(question)`: `anthropic.Anthropic()` client, `client.messages.create(model="claude-haiku-5-5", max_tokens=16000, messages=[{"role": "user", "content": question}])`, returns the joined text blocks.
- `ask_openai(question)`: `OpenAI()` client, `client.responses.create(model="gpt-6-luna", input=question)`, returns `response.output_text`.
- `if __name__ == "__main__":` prints the question and both answers.
- Model choice: small, cheap models on purpose (Haiku 5.5 and gpt-6-luna are priced the same). Rule of thumb: smallest model that passes an eval.

## Out of scope for Phase 0
Error handling, retries, logging, tests, structured output. These come in later phases; mention them as "later" at most.
