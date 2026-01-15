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
    customs_fee = models.FloatField() # пошлина
    customs_duty = models.FloatField() # сбор

    created_at = models.DateTimeField(auto_now_add=True)

    @property
    def total_cost_rub(self):
        return self.util_fee + self.customs_fee + self.customs_duty

class UtilFeeRule(models.Model):
    CAR_TYPES = [
        ('electro', 'Электро'),
        ('gas', 'Бензин'),
    ]

    car_type = models.CharField(max_length=20, choices=CAR_TYPES)
    engine_volume_min = models.FloatField()
    engine_volume_max = models.FloatField(
        null=True,
        blank=True
    )
    power_min = models.IntegerField()
    power_max = models.IntegerField(null=True, blank=True)
    age_category = models.CharField(max_length=10)

    commercial_coef = models.FloatField()
    commercial_fee = models.IntegerField()
    personal_coef = models.FloatField()
    personal_fee = models.IntegerField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.car_type} {self.power_min}-{self.power_max}HP {self.age_category}"

class CustomsFeeRule(models.Model):
    YEAR_TYPES = [
        ('0-3', '0-3'),
        ('3-5', '3-5'),
        ('5+', '5+'),
    ]

    year_type = models.CharField(max_length=5, choices=YEAR_TYPES)

    price_min = models.IntegerField()      # EUR
    price_max = models.IntegerField()      # EUR

    engine_volume_min = models.IntegerField()  # cm3
    engine_volume_max = models.IntegerField()  # cm3

    euros_per_1_cubic = models.FloatField()  # €/cm3

class CustomsDutyRule(models.Model):
    min_value = models.BigIntegerField(verbose_name="Минимальная стоимость ТС", help_text="Включительно от")
    max_value = models.BigIntegerField(verbose_name="Максимальная стоимость ТС",
                                       help_text="Включительно до, 0 если без ограничения")
    fee = models.DecimalField(verbose_name="Ставка сбора", max_digits=10, decimal_places=2)

