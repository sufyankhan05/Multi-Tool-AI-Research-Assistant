from pydantic import BaseModel, Field


#   Validate search arguments
class SearchInput(BaseModel):

    query: str = Field(
        min_length=3,
        max_length=100,
        description="A focused internet search query."
    )


# 	Validate mathematical arguments
class CalculatorInput(BaseModel):

    a: float = Field(
        description="First number.",
        allow_inf_nan=False
    )

    b: float = Field(
        description="Second number",
        allow_inf_nan=False
    )


#   Validate the final AI response
class ResearchResponse(BaseModel):

    answer: str = Field(
        description="Final answer to the user's question."
    )

    key_findings: list[str] = Field(
        description="Important findings from the research."
    )

    sources: list[str] | None = Field(
        description="Exact source URLs returned by search."
    )

    calculation: str | None = Field(
        default=None,
        description="Calculation performed, if applicable."
    )