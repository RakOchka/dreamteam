import requests


def get_rates():
    url = "https://www.cbr-xml-daily.ru/daily_json.js"
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    data = response.json()["Valute"]

    rates = {}
    for code in ("USD", "EUR", "CNY"):
        valute = data[code]
        rate_per_one = valute["Value"] / valute["Nominal"]
        rates[code] = round(rate_per_one, 2)

    return rates


def main():
    fio = "Амяльев Алексей Александрович"
    group = "М1126-38.04.05фт"

    print(f"ФИО: {fio}")
    print(f"Группа: {group}")

    rates = get_rates()
    print(f"RUB/USD: {rates['USD']}")
    print(f"RUB/EUR: {rates['EUR']}")
    print(f"RUB/CNY: {rates['CNY']}")


if __name__ == "__main__":
    main()
