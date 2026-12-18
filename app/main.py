# from app.coverage import calculate_coverage
# from app.pass_rate import calculate_pass_rate
from app.data_analyzer import analyze_coverage
import json
from pathlib import Path
import pandas as pd

def main():
    # total = 165
    # covered = 94
    # passed = 100
    # failed = 50
    # coverage = calculate_coverage(total, covered)
    # pass_rate = calculate_pass_rate(passed, failed)
    # print("Automotive AI Test Assistant")
    # print("----------------------------")
    # print(f"Total requirements: {total}")
    # print(f"Covered: {covered}")
    # print(f"Not covered: {total - covered}")
    # print(f"Coverage: {coverage}%")
    # print("----------------------------")
    # print(f"Total tests: {passed + failed}")
    # print(f"Passed: {passed}")
    # print(f"Failed: {failed}")
    # print(f"Pass rate: {pass_rate}%")

    root = Path(__file__).resolve().parents[1]

    requirements = pd.read_csv(
        root / "data" / "requirements.csv"
    )

    test_cases = pd.read_csv(
        root / "data" / "test_cases.csv"
    )

    result = analyze_coverage(
        requirements,
        test_cases
    )

    print(json.dumps(result, indent=4))

 
if __name__ == "__main__":
    main()