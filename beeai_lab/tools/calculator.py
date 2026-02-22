"""
beeai_lab/tools/calculator.py
------------------------------
SimpleCalculatorTool – a BeeAI Tool subclass for basic arithmetic.

Originally defined in t11.py; extracted here so the notebooks can import
it without duplicating the class definition.

Usage::

    from beeai_lab.tools.calculator import SimpleCalculatorTool

    tool = SimpleCalculatorTool()
"""

from typing import Any

from beeai_framework.context import RunContext
from beeai_framework.emitter import Emitter
from beeai_framework.tools import StringToolOutput, Tool, ToolRunOptions
from pydantic import BaseModel, Field


class CalculatorInput(BaseModel):
    """Input model for basic mathematical calculations."""

    expression: str = Field(
        description=(
            "Mathematical expression using +, -, *, / "
            "(e.g., '10 + 5', '20 - 8', '4 * 6', '15 / 3')"
        )
    )


class SimpleCalculatorTool(Tool[CalculatorInput, ToolRunOptions, StringToolOutput]):
    """A simple calculator tool for basic arithmetic: add, subtract, multiply, divide."""

    name = "SimpleCalculator"
    description = (
        "Performs basic arithmetic calculations: "
        "addition (+), subtraction (-), multiplication (*), and division (/)."
    )
    input_schema = CalculatorInput

    def __init__(self, options: dict[str, Any] | None = None) -> None:
        super().__init__(options)

    def _create_emitter(self) -> Emitter:
        return Emitter.root().child(
            namespace=["tool", "calculator", "basic"],
            creator=self,
        )

    def _safe_calculate(self, expression: str) -> float:
        """Safely evaluate basic arithmetic expressions."""
        expr = expression.replace(" ", "")
        allowed_chars = set("0123456789+-*/().")
        if not all(c in allowed_chars for c in expr):
            raise ValueError(
                "Only numbers and basic operators (+, -, *, /, parentheses) are allowed"
            )
        try:
            result = eval(expr, {"__builtins__": {}}, {})
            return float(result)
        except ZeroDivisionError:
            raise ValueError("Division by zero is not allowed")
        except Exception as e:
            raise ValueError(f"Invalid arithmetic expression: {str(e)}")

    async def _run(
        self,
        input: CalculatorInput,
        options: ToolRunOptions | None,
        context: RunContext,
    ) -> StringToolOutput:
        """Perform basic arithmetic calculations."""
        try:
            expression = input.expression.strip()
            result = self._safe_calculate(expression)

            output = "Simple Calculator\n"
            output += f"Expression: {expression}\n"
            output += f"Result: {result}\n"

            if "+" in expression:
                output += "Operation: Addition"
            elif "-" in expression:
                output += "Operation: Subtraction"
            elif "*" in expression:
                output += "Operation: Multiplication"
            elif "/" in expression:
                output += "Operation: Division"
            else:
                output += "Operation: Basic Arithmetic"

            return StringToolOutput(output)

        except ValueError as e:
            return StringToolOutput(f"Calculation Error: {str(e)}")
        except Exception as e:
            return StringToolOutput(f"Unexpected Error: {str(e)}")
