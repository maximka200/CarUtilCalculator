from django.db import models

class ImportedCar(models.Model):
    CURRENCY_CHOICES = [
        ("USD", "Доллар США"),
        ("EUR", "Евро"),
    ]

    year = models.IntegerField(verbose_name="Год выпуска")
    engine_volume = models.FloatField(verbose_name="Объём двигателя, л")
    engine_type = models.CharField(
        max_length=20,
        choices=[
            ("petrol", "Бензин"),
            ("diesel", "Дизель"),
        ],
        verbose_name="Тип двигателя",
    )
    power = models.IntegerField(verbose_name="Мощность, л.с.")

    price_currency = models.CharField(
        max_length=3,
        choices=CURRENCY_CHOICES,
        verbose_name="Валюта"
    )

    price_foreign = models.FloatField(
        verbose_name="Цена автомобиля"
    )

    price_rub = models.FloatField(
        verbose_name="Цена в рублях"
    )

    importer_type = models.CharField(
        max_length=20,
        choices=[
            ("individual", "Физическое лицо"),
            ("reseller", "Перекуп (физ. лицо)"),
            ("company", "Юридическое лицо"),
        ],
        verbose_name="Тип импортёра",
    )

    created_at = models.DateTimeField(auto_now_add=True)


class CostCalculation(models.Model):
    car = models.ForeignKey(
        ImportedCar,
        on_delete=models.CASCADE,
        related_name="calculations"
    )

    util_fee = models.FloatField()
    customs_fee = models.FloatField()
    customs_duty = models.FloatField()

    created_at = models.DateTimeField(auto_now_add=True)

    @property
    def total_cost_rub(self):
        return self.util_fee + self.customs_fee + self.customs_duty

