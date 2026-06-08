import requests
import csv


API_URL = "https://jsonplaceholder.typicode.com/users"


def fetch_data():
    response = requests.get(API_URL)

    if response.status_code != 200:
        print("API request failed")
        return []

    return response.json()


def save_to_csv(data):
    with open("output.csv", "w", newline="", encoding="utf-8") as file:

        writer = csv.writer(file)

        # header (adjust according to API)
        writer.writerow(["id", "name", "email"])

        for item in data:
            writer.writerow([
                item.get("id"),
                item.get("name"),
                item.get("email")
            ])


def main():
    data = fetch_data()

    if not data:
        return

    save_to_csv(data)

    print("CSV file created successfully")


if __name__ == "__main__":
    main()