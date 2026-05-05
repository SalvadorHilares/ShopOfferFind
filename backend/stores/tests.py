from django.test import TestCase
from stores.models import Store, Offer
from stores.services.migration_service import migrate_data_from_json
import json
import tempfile
import os
import io


class MigrationTestCase(TestCase):

    def setUp(self):
        temp = tempfile.NamedTemporaryFile(delete=False, suffix=".json")
        temp.close()

        self.temp_file_path = temp.name

        self.mock_data = {
            "stores": [
                {
                    "name": "Rokys Surco",
                    "address": "Av. Caminos del Inca",
                    "status": True,
                    "geography": {"lat": -12.16, "lng": -76.99},
                    "location": {
                        "district": "Surco",
                        "province": "Lima",
                        "department": "Lima"
                    },
                    "offers": [
                        {
                            "name": "Promo Surco 1",
                            "price": 25.90,
                            "description": "1/4 pollo",
                            "type": "Pollo",
                            "status": True
                        },
                        {
                            "name": "Promo Surco 2",
                            "price": 30.00,
                            "description": "Combo familiar",
                            "type": "Pollo",
                            "status": True
                        }
                    ]
                },
                {
                    "name": "Rokys Miraflores",
                    "address": "Av. Larco",
                    "status": True,
                    "geography": {"lat": -12.12, "lng": -77.03},
                    "location": {
                        "district": "Miraflores",
                        "province": "Lima",
                        "department": "Lima"
                    },
                    "offers": [
                        {
                            "name": "Promo Mira 1",
                            "price": 20.50,
                            "description": "Promo personal",
                            "type": "Hamburguesa",
                            "status": True
                        }
                    ]
                },
                {
                    "name": "Rokys San Isidro",
                    "address": "Av. Javier Prado",
                    "status": True,
                    "geography": {"lat": -12.10, "lng": -77.02},
                    "location": {
                        "district": "San Isidro",
                        "province": "Lima",
                        "department": "Lima"
                    },
                    "offers": [
                        {
                            "name": "Promo SI 1",
                            "price": 40.00,
                            "description": "Combo ejecutivo",
                            "type": "Pollo",
                            "status": True
                        },
                        {
                            "name": "Promo SI 2",
                            "price": 15.00,
                            "description": "Promo snack",
                            "type": "Hamburguesa",
                            "status": True
                        }
                    ]
                }
            ]
        }

        with open(self.temp_file_path, "w", encoding="utf-8") as f:
            json.dump(self.mock_data, f)

    def tearDown(self):
        if os.path.exists(self.temp_file_path):
            os.remove(self.temp_file_path)

    def test_migration_multiple_stores(self):
        fake_logger = io.StringIO()

        result = migrate_data_from_json(self.temp_file_path, logger=fake_logger)

        # 🔹 métricas
        self.assertEqual(result["stores"], 3)
        self.assertEqual(result["offers"], 5)
        self.assertGreater(result["time"], 0)

        # 🔹 DB counts
        self.assertEqual(Store.objects.count(), 3)
        self.assertEqual(Offer.objects.count(), 5)

        # 🔹 validar relaciones por tienda
        surco = Store.objects.get(name="Rokys Surco")
        mira = Store.objects.get(name="Rokys Miraflores")
        si = Store.objects.get(name="Rokys San Isidro")

        self.assertEqual(surco.offers.count(), 2)
        self.assertEqual(mira.offers.count(), 1)
        self.assertEqual(si.offers.count(), 2)

        # 🔹 validar categorías mezcladas
        pollo_offers = Offer.objects.filter(category="Pollo").count()
        burger_offers = Offer.objects.filter(category="Hamburguesa").count()

        self.assertEqual(pollo_offers, 3)
        self.assertEqual(burger_offers, 2)

        # 🔹 validar coordenadas
        self.assertEqual(surco.lat, -12.16)
        self.assertEqual(mira.lng, -77.03)

    def test_soft_delete_behavior(self):
        migrate_data_from_json(self.temp_file_path)

        store = Store.objects.first()
        store.delete()

        self.assertEqual(Store.objects.count(), 2)
        self.assertEqual(Store.all_objects.count(), 3)