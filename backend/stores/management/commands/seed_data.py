from django.core.management.base import BaseCommand
from stores.services.migration_service import migrate_data_from_json


class Command(BaseCommand):
    help = "Importa datos desde JSON con métricas"

    def add_arguments(self, parser):
        parser.add_argument("--file", type=str, required=True)

    def handle(self, *args, **kwargs):
        file_path = kwargs["file"]

        self.stdout.write(self.style.WARNING(f"\n🚀 Iniciando importación..."))

        result = migrate_data_from_json(file_path, logger=self.stdout)

        self.stdout.write(self.style.SUCCESS("\n✅ Importación completada"))
        self.stdout.write(self.style.SUCCESS(
            f"📊 Stores: {result['stores']} | Offers: {result['offers']} | Tiempo: {result['time']:.2f}s"
        ))