import requests


def get_exchange_rate(amount, from_currency, to_currency):

    url = "https://api.frankfurter.app/latest"

    params = {
        "amount": amount,
        "from": from_currency,
        "to": to_currency
    }


    response = requests.get(url, params=params)

    data = response.json()


    if "rates" not in data:
        return "Currency conversion failed."


    result = data["rates"][to_currency]


    return f"{amount} {from_currency} = {result} {to_currency}"



if __name__ == "__main__":

    print(get_exchange_rate(100, "EUR", "USD"))