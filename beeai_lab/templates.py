"""
SimplePromptTemplate – a lightweight mustache-style prompt renderer.

Originally defined inline in t3.py; extracted here so notebooks can
import it without duplicating the class definition.

Usage::

    from beeai_lab.templates import SimplePromptTemplate

    tpl = SimplePromptTemplate("Hello, {{name}}!")
    print(tpl.render({"name": "World"}))   # Hello, World!
"""


class SimplePromptTemplate:
    """Simple prompt template using Python string formatting.

    Template variables use double-brace mustache syntax: ``{{variable}}``.
    At render time each ``{{key}}`` placeholder is replaced with the
    corresponding value from the *variables* dict.

    Example::

        >>> tpl = SimplePromptTemplate("Project: {{name}}, Timeline: {{timeline}}")
        >>> tpl.render({"name": "Alpha", "timeline": "3 months"})
        'Project: Alpha, Timeline: 3 months'
    """

    def __init__(self, template: str) -> None:
        self.template = template

    def render(self, variables: dict) -> str:
        """Render the template with provided variables.

        Parameters
        ----------
        variables:
            Mapping of variable names to their replacement values.

        Returns
        -------
        str
            The rendered prompt string.
        """
        formatted_template = self.template
        for key in variables:
            formatted_template = formatted_template.replace(
                f"{{{{{key}}}}}", f"{{{key}}}"
            )
        return formatted_template.format(**variables)
