from django.contrib import admin
from .models import ImportedCar, CostCalculation

@admin.register(ImportedCar)
class ImportedCarAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'year',
        'engine_volume',
        'engine_type',
        'power',
        'price_foreign',
        'price_rub',
        'importer_type',
    )

    search_fields = (
        'engine_type',
        'importer_type',
    )

    list_filter = (
        'engine_type',
        'importer_type',
        'year',
    )


@admin.register(CostCalculation)
class CostCalculationAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'car',
        'util_fee',
        'customs_fee',
        'customs_duty',
        'total_cost_rub',
        'created_at',
    )

    search_fields = (
        'car__year',
        'car__engine_type',
    )
