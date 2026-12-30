from enum import Enum
from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    model_validator
)

class TestTechnique(str, Enum):
    BVA = "Boundary Value Analysis"
    EP = "Equivalence Partitioning"
    NEGATIVE = "Negative Testing"
    FUNCTIONAL = "Functional Testing"

class TestStep(BaseModel):
    model_config = ConfigDict(extra="forbid")
    step: int = Field(strict=True, ge=1)
    action: str
    expected: str

class TestCaseSpecification(BaseModel):
    model_config = ConfigDict(extra="forbid")
    requirement_id: str
    objective: str
    technique: TestTechnique
    preconditions: list[str]
    steps: list[TestStep]
    assumptions: list[str]
    open_questions: list[str]

    @model_validator(mode="after")
    def validate_steps(self):

        if not self.steps:
            raise ValueError("Missing test steps")

        numbers = [step.step for step in self.steps]

        expected = list(range(1, len(self.steps) + 1))

        if numbers != expected:
            raise ValueError(
                "Invalid step numbering"
            )

        return self
