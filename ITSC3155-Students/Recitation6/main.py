from fastapi import FastAPI
from pydantic import BaseModel
from typing import Union


app = FastAPI()


class Food(BaseModel):
    id: int
    name: str
    price: float


food_instance = [Food(id=1, name="ham", price=5.2), Food(id=2, name="bread", price=2.5)]


@app.get("/")
def read_all():
    return food_instance


@app.get("/items/{item_id}")
def read_item(item_id: int):
    for item in food_instance:
        if item.id == item_id:
            return item
    return "Item not Found!"


@app.post("/items")
def write_item(food: Food):
    food_instance.append(food)
    return food_instance


@app.put("/items/{item_id}")
def update_item(item_id: int, item: Food):
    is_found = False
    for index, instance in enumerate(food_instance):
        if instance.id == item_id:
            food_instance[index] = Food(id=item.id, name=item.name, price=item.price)
            is_found = True
            break
    if not is_found:
        return "Item not Found!"

    return food_instance


@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    is_found = False
    for index, instance in enumerate(food_instance):
        if instance.id == item_id:
            del food_instance[index]
            is_found = True
            break
    if not is_found:
        return "Item not Found!"

    return food_instance

@app.put("/items/{item_id}/discount")
def apply_discount_q(item_id: int, percent: float):
    # percent comes in as a query param, e.g. /items/2/discount?percent=15
    if percent <= 0 or percent >= 100:
        return {"detail": "percent must be between 0 and 100 (e.g., 15)"}

    for idx, instance in enumerate(food_instance):
        if instance.id == item_id:
            old_price = instance.price
            new_price = round(old_price * (1 - percent / 100.0), 2)
            updated = Food(id=instance.id, name=instance.name, price=new_price)
            food_instance[idx] = updated
            return {
                "id": updated.id,
                "name": updated.name,
                "old_price": old_price,
                "percent_off": percent,
                "price": updated.price
            }

    return {"detail": "Item not Found!"}
