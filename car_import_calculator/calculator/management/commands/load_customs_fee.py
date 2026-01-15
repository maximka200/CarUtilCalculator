from django.core.management.base import BaseCommand
from calculator.models import CustomsFeeRule


CUSTOMS_FEE_0_3 = [
    {
        "year_type": "0-3",
        "price_min": 0,
        "price_max": 8500,
        "engine_volume_min": 0,
        "engine_volume_max": 10000,
        "euros_per_1_cubic": 2.5,
    },
    {
        "year_type": "0-3",
        "price_min": 8500,
        "price_max": 16700,
        "engine_volume_min": 0,
        "engine_volume_max": 10000,
        "euros_per_1_cubic": 3.5,
    },
    {
        "year_type": "0-3",
        "price_min": 16700,
        "price_max": 42300,
        "engine_volume_min": 0,
        "engine_volume_max": 10000,
        "euros_per_1_cubic": 5.5,
    },
    {
        "year_type": "0-3",
        "price_min": 42300,
        "price_max": 84500,
        "engine_volume_min": 0,
        "engine_volume_max": 10000,
        "euros_per_1_cubic": 7.5,
    },
    {
        "year_type": "0-3",
        "price_min": 84500,
        "price_max": 169000,
        "engine_volume_min": 0,
        "engine_volume_max": 10000,
        "euros_per_1_cubic": 15,
    },
    {
        "year_type": "0-3",
        "price_min": 169000,
        "price_max": 10_000_000,
        "engine_volume_min": 0,
        "engine_volume_max": 10000,
        "euros_per_1_cubic": 20,
    },
    {
        "year_type": "3-5",
        "price_min": 0,
        "price_max": 0,
        "engine_volume_min": 0,
        "engine_volume_max": 1000,
        "euros_per_1_cubic": 1.5,
    },
    {
        "year_type": "3-5",
        "price_min": 0,
        "price_max": 0,
        "engine_volume_min": 1000,
        "engine_volume_max": 1500,
        "euros_per_1_cubic": 1.7,
    },
    {
        "year_type": "3-5",
        "price_min": 0,
        "price_max": 0,
        "engine_volume_min": 1500,
        "engine_volume_max": 1800,
        "euros_per_1_cubic": 2.5,
    },
    {
        "year_type": "3-5",
        "price_min": 0,
        "price_max": 0,
        "engine_volume_min": 1800,
        "engine_volume_max": 2300,
        "euros_per_1_cubic": 2.7,
    },
    {
        "year_type": "3-5",
        "price_min": 0,
        "price_max": 0,
        "engine_volume_min": 2300,
        "engine_volume_max": 3000,
        "euros_per_1_cubic": 3,
    },
    {
        "year_type": "3-5",
        "price_min": 0,
        "price_max": 0,
        "engine_volume_min": 3000,
        "engine_volume_max": 10000,
        "euros_per_1_cubic": 3.6,
    },
    {
        "year_type": "5+",
        "price_min": 0,
        "price_max": 0,
        "engine_volume_min": 0,
        "engine_volume_max": 1000,
        "euros_per_1_cubic": 3,
    },
    {
        "year_type": "5+",
        "price_min": 0,
        "price_max": 0,
        "engine_volume_min": 1000,
        "engine_volume_max": 1500,
        "euros_per_1_cubic": 3.2,
    },
    {
        "year_type": "5+",
        "price_min": 0,
        "price_max": 0,
        "engine_volume_min": 1500,
        "engine_volume_max": 1800,
        "euros_per_1_cubic": 3.5,
    },
    {
        "year_type": "5+",
        "price_min": 0,
        "price_max": 0,
        "engine_volume_min": 1800,
        "engine_volume_max": 2300,
        "euros_per_1_cubic": 4.8,
    },
    {
        "year_type": "5+",
        "price_min": 0,
        "price_max": 0,
        "engine_volume_min": 2300,
        "engine_volume_max": 3000,
        "euros_per_1_cubic": 5,
    },
    {
        "year_type": "5+",
        "price_min": 0,
        "price_max": 0,
        "engine_volume_min": 3000,
        "engine_volume_max": 10000,
        "euros_per_1_cubic": 5.7,
    },
]


class Command(BaseCommand):
    def handle(self, *args, **options):
        CustomsFeeRule.objects.all().delete()

        objects = [
            CustomsFeeRule(**rule)
            for rule in CUSTOMS_FEE_0_3
        ]

        CustomsFeeRule.objects.bulk_create(objects)

        self.stdout.write(
            self.style.SUCCESS(f"Loaded {len(objects)} customs fee rules")
        )
