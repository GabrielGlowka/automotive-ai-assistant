from app.coverage import calculate_coverage
from app.pass_rate import calculate_pass_rate


def main():
    total = 165
    covered = 94

    passed = 100
    failed = 50

    coverage = calculate_coverage(total, covered)
    pass_rate = calculate_pass_rate(passed, failed)

    print("Automotive AI Test Assistant")
    print("----------------------------")
    print(f"Total requirements: {total}")
    print(f"Covered: {covered}")
    print(f"Not covered: {total - covered}")
    print(f"Coverage: {coverage}%")

    print("----------------------------")
    print(f"Total tests: {passed + failed}")
    print(f"Passed: {passed}")
    print(f"Failed: {failed}")
    print(f"Pass rate: {pass_rate}%")

if __name__ == "__main__":
    main()