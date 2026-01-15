from django.core.management.base import BaseCommand
from calculator.models import CustomsDutyRule

CUSTOMS_FEES = [
    {"min_value": 0, "max_value": 200_000, "fee": 1067.00},
    {"min_value": 200_001, "max_value": 450_000, "fee": 2134.00},
    {"min_value": 450_001, "max_value": 1_200_000, "fee": 4269.00},
    {"min_value": 1_200_001, "max_value": 2_700_000, "fee": 11746.00},
    {"min_value": 2_700_001, "max_value": 4_200_000, "fee": 16524.00},
    {"min_value": 4_200_001, "max_value": 5_500_000, "fee": 21344.00},
    {"min_value": 5_500_001, "max_value": 7_000_000, "fee": 27540.00},
    {"min_value": 7_000_001, "max_value": 1_000_000_000, "fee": 30000.00},
]

class Command(BaseCommand):
    help = "Load customs fees into the database"

    def handle(self, *args, **options):
        # Удаляем старые записи
        CustomsDutyRule.objects.all().delete()

        # Создаём объекты
        objects = [CustomsDutyRule(**fee) for fee in CUSTOMS_FEES]

        # Массовое создание
        CustomsDutyRule.objects.bulk_create(objects)

        self.stdout.write(
            self.style.SUCCESS(f"Loaded {len(objects)} customs fee rules")
        )
