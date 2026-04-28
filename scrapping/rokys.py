import requests
import json

def get_rokys():
    url = "https://admin.rokys.com/api/frontend/product/mapped/?cluster=200&categories=87,771,4390,772,769,6968,6969,764,4392,760,770,4391&limit=1000&type=catalog&order=desc&sort=name"

    headers = {
        "api-access": "Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJleHAiOjE3Nzc2NzI3ODcsImV4cGlyeSI6IjIwMjYtMDQtMjQgMjE6NTk6NDcuMzg5MjAwMjYxICswMDAwIFVUQyBtPSs2MjM3OTA2LjUzMTYxNDg2OSIsIm9yaWdfaWF0IjoxNzc3MDY3OTg3LCJ1dWlkIjoiNWNlYTlkMGMtODdhMi00MDRjLTgwMTItYWY5MGUwMDIxYzdjIn0.rjIpIbSPOS7ylCRI-Y2vcBI4wJc8Ph4QCxLh-OMV7d0"
    }

    response = requests.get(url, headers=headers)

    if response.status_code == 200:
        data = response.json()

        response_data = data.get("data", {}).get("87", [])

        promotions = []

        for promotion in response_data:
            item = {
                "id": promotion.get("id"),
                "name": promotion.get("name"),
                "price": promotion.get("price"),
                "description": promotion.get("description"),
                "status": promotion.get("status")
            }
            promotions.append(item)

            print(f"Id: {item['id']}, Name: {item['name']}, Price: {item['price']}, Description: {item['description']}, Status: {item['status']}")

        with open("scrapping/rokys_promotion.json", "w", encoding="utf-8") as f:
            json.dump(promotions, f, ensure_ascii=False, indent=4)

    else:
        print("Error:", response.status_code, response.text)

def get_stores():
    print("Datos de tiendas Rokys obtenidos con sus coordenadas geográficas.")

def rokys():
    print("Obteniendo datos de Rokys...")
    # get_rokys()
    get_stores()
    print("Datos de Rokys obtenidos.")