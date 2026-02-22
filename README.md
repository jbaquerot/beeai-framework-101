# BeeAI Framework 101

Hands-on lab notebooks for the **Agentic AI System with BeeAI Framework** course.

## What you will learn

| Notebook | Topics | Source scripts |
|---|---|---|
| `01_basic_chat` | ChatModel, messages, response parsing | t2 |
| `02_prompt_templates` | SimplePromptTemplate, mustache vars, multi-scenario | t3 |
| `03_structured_output` | Pydantic schemas, `create_structure()` | t4 |
| `04_agents` | RequirementAgent progression: minimal → Wikipedia → ThinkTool → controlled → ReAct → HITL | t5–t10 |
| `05_multi_agent` | Custom tools, multi-agent handoff, travel planner | t11–t12 |

## Setup

### 1. Create and activate a virtual environment

```bash
cd beeai-framework-101
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
```

### 2. Install the package and its dependencies

```bash
pip install -e ".[dev]"
```

The `-e` flag installs `beeai_lab` in editable mode so notebook imports always
reflect the latest code without reinstalling.

### 3. Configure credentials

```bash
cp .env.example .env
# Edit .env and fill in your API keys
```

### 4. Register the Jupyter kernel and launch

```bash
python -m ipykernel install --user --name beeai-lab --display-name "BeeAI Lab"
jupyter notebook notebooks/
```

Select the **BeeAI Lab** kernel when opening each notebook.

## Project layout

```
beeai_lab/              Support package imported by all notebooks
  config.py             Loads .env and sets environment variables
  constants.py          Shared SYSTEM_INSTRUCTIONS and ANALYSIS_QUERY
  templates.py          SimplePromptTemplate class
  tools/
    calculator.py       SimpleCalculatorTool (BeeAI Tool subclass)
notebooks/              Executable lab notebooks (run top to bottom)
  01_basic_chat.ipynb
  02_prompt_templates.ipynb
  03_structured_output.ipynb
  04_agents.ipynb
  05_multi_agent.ipynb
```

## Skills Network users

If you are running inside the Skills Network lab environment, credentials are
already pre-loaded. `WATSONX_PROJECT_ID` defaults to `skills-network` automatically.
