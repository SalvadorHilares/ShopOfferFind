import json
import time
from stores.models import Store, Offer


def migrate_data_from_json(file_path, logger=None):
    start_time = time.time()

    total_stores = 0
    total_offers = 0

    def log(msg):
        if logger:
            logger.write(msg)
        else:
            print(msg)

    log(f"📂 Leyendo archivo: {file_path}")

    with open(file_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    stores_data = data.get("stores", [])
    log(f"📊 Total stores en JSON: {len(stores_data)}")

    for store_data in stores_data:
        store = Store.objects.create(
            name=store_data.get("name"),
            address=store_data.get("address"),
            lat=store_data.get("geography", {}).get("lat"),
            lng=store_data.get("geography", {}).get("lng"),
            district=store_data.get("location", {}).get("district"),
            province=store_data.get("location", {}).get("province"),
            department=store_data.get("location", {}).get("department"),
            status=store_data.get("status", True),
        )

        total_stores += 1

        offers = store_data.get("offers", [])
        log(f"➡️ Store '{store.name}' con {len(offers)} offers")

        for offer_data in offers:
            Offer.objects.create(
                name=offer_data.get("name"),
                price=offer_data.get("price"),
                category=offer_data.get("type"),
                description=offer_data.get("description"),
                status=offer_data.get("status", True),
                store=store
            )

            total_offers += 1

    end_time = time.time()
    duration = end_time - start_time

    # 🔥 métricas finales
    log("\n📈 RESULTADOS:")
    log(f"🏪 Stores insertados: {total_stores}")
    log(f"🍗 Offers insertados: {total_offers}")
    log(f"⏱ Tiempo total: {duration:.2f} segundos")

    if duration > 0:
        log(f"⚡ Rendimiento: {total_offers / duration:.2f} offers/seg")

    return {
        "stores": total_stores,
        "offers": total_offers,
        "time": duration
    }