from pathlib import Path
import pandas as pd
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from app.coverage import calculate_coverage
from app.metrics import calculate_metrics
from app.data_analyzer import analyze_coverage
import openai
from pydantic import Field
from app.llm_client import generate_test_case
from app.llm_client import generate_structured_test_case
from ollama import ResponseError
from pydantic import ValidationError
from app.local_llm import generate_local_test_case

app = FastAPI(
    title="Automotive AI Test Assistant",
    version="1.0.0"
)

ROOT = Path(__file__).resolve().parents[1]

class CoverageRequest(BaseModel):
    total: int
    covered: int

class MetricsRequest(BaseModel):
    actual: list[float]
    predicted: list[float]

class TestCaseRequest(BaseModel):
    requirement: str = Field(
        min_length=1,
        max_length=10000
    )

class StructuredTestRequest(BaseModel):
    requirement_id: str = Field(
        min_length=1
    )
    requirement: str = Field(
        min_length=1,
        max_length=10000
    )

@app.get("/health")
def health():
    return {"status": "OK"}

@app.get("/coverage")
def get_coverage():

    requirements = pd.read_csv(
        ROOT / "data" / "requirements.csv"
    )

    test_cases = pd.read_csv(
        ROOT / "data" / "test_cases.csv"
    )

    return analyze_coverage(
        requirements,
        test_cases
    )

@app.post("/coverage/calculate")
def calculate(request: CoverageRequest):

    try:
        result = calculate_coverage(
            request.total,
            request.covered
        )

        return {
            "total": request.total,
            "covered": request.covered,
            "coverage": result
        }

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

@app.post("/metrics")
def metrics(request: MetricsRequest):

    try:
        return calculate_metrics(
            request.actual,
            request.predicted
        )

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

@app.post("/ai/generate-tests")
def generate_tests(request: TestCaseRequest):

    try:
        return generate_test_case(
            request.requirement
        )

    except ValueError:
        raise HTTPException(
            status_code=400,
            detail="Invalid requirement"
        )

    except openai.RateLimitError:
        raise HTTPException(
            status_code=429,
            detail="AI service limit exceeded"
        )

    except openai.APITimeoutError:
        raise HTTPException(
            status_code=504,
            detail="AI service timeout"
        )

    except openai.APIError:
        raise HTTPException(
            status_code=502,
            detail="AI service error"
        )

    except (RuntimeError, KeyError):
        raise HTTPException(
            status_code=503,
            detail="AI service unavailable"
        )

@app.post("/ai/generate-structured-test")
def generate_structured_test(
    request: StructuredTestRequest
):

    try:

        result = generate_structured_test_case(
            request.requirement_id,
            request.requirement
        )

        return {
            "status": "DRAFT",
            "review_required": True,
            "test_case": result.model_dump(
                mode="json"
            )
        }

    except ValueError:
        raise HTTPException(
            status_code=422,
            detail="Validation failed"
        )

    except openai.RateLimitError:
        raise HTTPException(
            status_code=429,
            detail="AI service limit exceeded"
        )

    except openai.APIError:
        raise HTTPException(
            status_code=502,
            detail="AI service error"
        )

    except (RuntimeError, KeyError):
        raise HTTPException(
            status_code=503,
            detail="AI service unavailable"
        )

@app.post("/ai/local/generate-test")
def generate_local_test(
    request: StructuredTestRequest
):

    try:

        result = generate_local_test_case(
            request.requirement_id,
            request.requirement
        )

        return {
            "provider": "ollama",
            "status": "DRAFT",
            "review_required": True,
            "test_case": result.model_dump(
                mode="json"
            )
        }

    except ValidationError:
        raise HTTPException(
            status_code=502,
            detail="Invalid model output"
        )

    except ValueError:
        raise HTTPException(
            status_code=422,
            detail="Validation failed"
        )

    except ResponseError:
        raise HTTPException(
            status_code=502,
            detail="Ollama response error"
        )

    except ConnectionError:
        raise HTTPException(
            status_code=503,
            detail="Ollama unavailable"
        )
