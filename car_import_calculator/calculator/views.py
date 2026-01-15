from django.shortcuts import render
from .forms import ImportedCarForm
from .models import CostCalculation, ImportedCar, UtilFeeRule
from .services import (calculate_util_fee, get_currency_rates,
                       calculate_euros_per_1_cubic_customs_fee, calculate_customs_duty)


def calculate_view(request):
    form = ImportedCarForm(request.POST or None)
    rates = get_currency_rates()

    if request.method == "POST" and form.is_valid():
        car = form.save(commit=False)

        if car.price_foreign is None or not car.price_currency or car.price_currency not in rates:
            form.add_error("price_foreign", "Введите цену и выберите валюту")
        else:
            rate = rates[car.price_currency]
            car.price_rub = round(car.price_foreign * rate, 2)
            car.save()

            util_fee = calculate_util_fee(
                year=car.year,
                engine_volume=car.engine_volume,
                power=car.power,
                engine_type=car.engine_type,
                importer_type=car.importer_type,
            )

            customs_fee = calculate_euros_per_1_cubic_customs_fee(
                year=car.year,
                engine_volume=car.engine_volume,
                engine_type=car.engine_type,
                price = car.price_foreign
            ) * rate * car.engine_volume

            customs_duty = calculate_customs_duty(
                price_in_rub=car.price_foreign,
            )

            CostCalculation.objects.create(
                car=car,
                util_fee=util_fee,
                customs_fee=customs_fee,
                customs_duty=customs_duty,
            )

            form = ImportedCarForm()

    calculations = (
        CostCalculation.objects
        .select_related("car")
        .order_by("-created_at")[:10]
    )

    return render(
        request,
        "calculator/index.html",
        {
            "form": form,
            "calculations": calculations,
            "rates": rates,
        },
    )
