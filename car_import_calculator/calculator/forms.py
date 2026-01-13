from django import forms
from .models import ImportedCar


class ImportedCarForm(forms.ModelForm):
    class Meta:
        model = ImportedCar
        fields = [
            "year",
            "engine_volume",
            "engine_type",
            "power",
            "price_currency",
            "price_foreign",
            "importer_type",
        ]

        labels = {
            "year": "Год выпуска",
            "engine_volume": "Объём двигателя (л)",
            "engine_type": "Тип двигателя",
            "power": "Мощность (л.с.)",
            "price_currency": "Валюта",
            "price_foreign": "Цена автомобиля",
            "importer_type": "Тип импортёра",
        }
