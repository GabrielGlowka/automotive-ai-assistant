from pydantic import BaseModel, Field, ValidationError
from enum import Enum
import json

class USBMeasurement(BaseModel):
    voltage: float = Field(ge=0, le=48)
    current: float = Field(ge=0, le=5)
    temperature: float = Field(ge=-40, le=125)

class TestStatus(str, Enum):
    PASS = "PASS"
    FAIL = "FAIL"
    BLOCKED = "BLOCKED"
    NOT_RUN = "NOT_RUN"

class TestResult(BaseModel):
    test_id: str
    status: TestStatus

class CoverageResult(BaseModel):
    total: int
    covered: int
    coverage: float

try:

    measurement2 = USBMeasurement(
        voltage=50,
        current=6,
        temperature=85
    )

except ValidationError as er:

    print(er)
    print(er.errors())

result = TestResult(
    test_id="TC001",
    status="PASS"
)

print(result.model_dump(mode="json"))

data = {
    "total": 165,
    "covered": 94,
    "coverage": 56.97
}

print(data)

# Dictionary -> Pydantic object
result2 = CoverageResult.model_validate(data)
print(result2)

# Pydantic object -> Dictionary
dictionary = result2.model_dump()
print(dictionary)

# Pydantic object -> JSON
json_data = result2.model_dump_json(indent=4)
print(json_data)

# JSON -> Pydantic object
restored = CoverageResult.model_validate_json(json_data)
print(restored)

print(
    json.dumps(
        CoverageResult.model_json_schema(),
        indent=4
    )
)