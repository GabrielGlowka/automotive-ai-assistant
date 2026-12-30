from pydantic import (
    BaseModel,
    Field,
    model_validator
)

class CoverageRequest(BaseModel):
    total: int = Field(gt=0)
    covered: int = Field(ge=0)

    @model_validator(mode="after")
    def validate_coverage(self):

        if self.covered > self.total:
            raise ValueError(
                "Covered exceeds total"
            )

        return self

request = CoverageRequest(
    total=100,
    covered=101
)
