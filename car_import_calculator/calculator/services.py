import requests
import xml.etree.ElementTree as elemTree
from datetime import datetime
from .models import UtilFeeRule, CustomsFeeRule, CustomsDutyRule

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


def calculate_util_fee (year=None, engine_volume=None, power=None, engine_type=None, importer_type=None):
    current_year = datetime.now().year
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

def calculate_euros_per_1_cubic_customs_fee(year=None, engine_volume=None, engine_type=None, price=None):
    if engine_type == 'electro':
        return 0

    current_year = datetime.now().year
    year_diff = current_year - year
    if year_diff < 3:
        age_category = "0-3"
    elif year_diff < 5:
        age_category = "3-5"
    else:
        age_category = "5+"

    rules = CustomsFeeRule.objects.filter(
        year_type=age_category,
    )

    if age_category == "0-3":
        for rule in rules:
            if rule.price_min <= price <= rule.price_max:
                return rule.euros_per_1_cubic

    for rule in rules:
        if rule.engine_volume_min <= engine_volume <= rule.engine_volume_max:
            return rule.euros_per_1_cubic

    return 0

def calculate_customs_duty(price_in_rub):
    rules = CustomsDutyRule.objects.all()
    for rule in rules:
        if rule.min_value <= price_in_rub <= rule.max_value:
            return rule.fee

