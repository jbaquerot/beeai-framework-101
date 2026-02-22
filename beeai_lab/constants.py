"""
Shared constants used across the agent progression examples
(notebook 04_agents, covering t5–t10).

These strings are identical to the originals in t5.py–t10.py so that
the notebook examples remain faithful to the lab material.
"""

# Cybersecurity analyst system prompt – shared by all RequirementAgent examples.
SYSTEM_INSTRUCTIONS: str = """You are an expert cybersecurity analyst specializing in threat assessment and risk analysis.

Your methodology:
1. Analyze the threat landscape systematically
2. Research authoritative sources when available
3. Provide comprehensive risk assessment with actionable recommendations
4. Focus on practical, implementable security measures"""

# Consistent query used in every agent example (t5–t10).
ANALYSIS_QUERY: str = (
    "Analyze the cybersecurity risks of quantum computing for financial institutions.\n"
    "    What are the main threats, timeline for concern, and recommended preparation strategies?"
)
