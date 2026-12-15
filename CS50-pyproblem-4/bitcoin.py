import os
import requests
import sys
from dotenv import load_dotenv

load_dotenv()
kies = os.getenv("key")
url = f"https://rest.coincap.io/v3/assets/bitcoin?apiKey={kies}"

def bitcalc():
    try:
        arg = sys.argv[1]
        arg = float(arg)
        response = requests.get(url)
        data = response.json()
        price = float(data["data"]["priceUsd"])
        reply = price * arg
    except (IndexError, ValueError):
        sys.exit("\nError: Input cannot be converted to a float/decimal\n")
    except requests.RequestException:
        sys.exit("\nError: Invalid URL or API key\n")
    reply = f"{reply:,.4f}"
    print(f"\n${reply}\n")

if __name__ == "__main__":
    bitcalc()