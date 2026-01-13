import requests
import xml.etree.ElementTree as elemTree
from datetime import date


CBR_URL = "https://www.cbr.ru/scripts/XML_daily.asp"


def get_currency_rates():
    response = requests.get(CBR_URL, timeout=5)
    response.raise_for_status()

    root = elemTree.fromstring(response.content)

    rates = {}
    for valute in root.findall("Valute"):
        char_code = valute.find("CharCode").text
        value = valute.find("Value").text.replace(",", ".")
        nominal = valute.find("Nominal").text

        rates[char_code] = float(value) / int(nominal)

    return rates


def calculate_util_fee(*, year, engine_volume, power, importer_type):
    current_year = date.today().year
    age = current_year - year

    base_fee = 20000

    if age > 3:
        base_fee *= 1.5
    if engine_volume > 2.0:
        base_fee *= 2
    if power > 150:
        base_fee *= 1.3

    if importer_type == "company":
        base_fee *= 2
    elif importer_type == "reseller":
        base_fee *= 1.5

    return round(base_fee, 2)
