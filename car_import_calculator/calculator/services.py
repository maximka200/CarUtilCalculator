import requests
import xml.etree.ElementTree as elemTree

from .models import UtilFeeRule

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


def calculate_util_fee(car=None, *, year=None, engine_volume=None, power=None, engine_type=None, importer_type=None):
    if car:
        year = car.year
        engine_volume = getattr(car, "engine_volume", None)
        power = getattr(car, "power", None)
        engine_type = getattr(car, "engine_type", None)
        importer_type = getattr(car, "importer_type", None)
    elif None in (year, engine_volume, power, engine_type, importer_type):
        raise ValueError("Нужно передать либо car, либо все параметры отдельно")

    current_year = 2026
    age_category = "0-3" if (current_year - year) <= 3 else "3+"

    if engine_type == 'electro':
        rules = UtilFeeRule.objects.filter(
            car_type='electro',
            engine_volume_min=0,
            engine_volume_max__isnull=True,
            power_min__lte=power
        ).order_by('power_max')
    else:
        rules = UtilFeeRule.objects.filter(
            car_type='gas',
            engine_volume_min__lte=engine_volume,
            power_min__lte=power
        ).order_by('engine_volume_max', 'power_max')

    for rule in rules:
        power_ok = rule.power_max is None or power <= rule.power_max
        age_ok = rule.age_category == age_category

        if engine_type == 'electro':
            volume_ok = True
        else:
            volume_ok = rule.engine_volume_max is None or engine_volume <= rule.engine_volume_max

        if power_ok and age_ok and volume_ok:
            if importer_type == "individual":
                return rule.personal_fee
            else:
                return rule.commercial_fee

    return 0
