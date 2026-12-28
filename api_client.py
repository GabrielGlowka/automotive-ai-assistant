import requests

BASE_URL = "http://127.0.0.1:8000"

def main():

    payload = {
        "total": 165,
        "covered": 94
    }

    try:
        response = requests.post(
            f"{BASE_URL}/coverage/calculate",
            json=payload,
            timeout=10
        )

        response.raise_for_status()

        result = response.json()

        print("HTTP Status:", response.status_code)
        print("Coverage:", result["coverage"], "%")

    except requests.exceptions.RequestException as error:
        print("API error:", error)

if __name__ == "__main__":
    main()
    