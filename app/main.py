from app.coverage import calculate_coverage


def main():
    total = 165
    covered = 94

    coverage = calculate_coverage(
        total, covered
    )

    print("Automotive AI Test Assistant")
    print("----------------------------")
    print(f"Total requirements: {total}")
    print(f"Covered: {covered}")
    print(f"Not covered: {total - covered}")
    print(f"Coverage: {coverage}%")


if __name__ == "__main__":
    main()