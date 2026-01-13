from django.shortcuts import render
from .forms import ImportedCarForm
from .models import CostCalculation
from .services import calculate_util_fee, get_currency_rates


def calculate_view(request):
    form = ImportedCarForm(request.POST or None)
    rates = get_currency_rates()

    if request.method == "POST" and form.is_valid():
        car = form.save(commit=False)

        rate = rates.get(car.price_currency)
        car.price_rub = round(car.price_foreign * rate, 2)
        car.save()

        util_fee = calculate_util_fee(
            year=car.year,
            engine_volume=car.engine_volume,
            power=car.power,
            importer_type=car.importer_type,
        )

        customs_fee = car.price_rub * 0.15
        customs_duty = 5000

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
