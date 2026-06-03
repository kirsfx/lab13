class Restaurant:
    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name=restaurant_name
        self.cuisine_type=cuisine_type
    def describe_restaurant(self):
        print(f"Ресторан называется {self.restaurant_name}")
        print(f"Тип кухни {self.cuisine_type}")
    def open_restaurant(self):
        print(f"{self.restaurant_name} открыт!")
newrest=Restaurant("Папа Миша","Русская")

print(newrest.restaurant_name)
print(newrest.cuisine_type)
newrest.describe_restaurant()
newrest.open_restaurant()

rest1=Restaurant("Ам-Ням","американская")
rest2=Restaurant("Как дома","грузинская")
rest3=Restaurant("Выльтор","домашняя")
print("\nресторан 1")
rest1.describe_restaurant()
print("\nресторан 2")
rest2.describe_restaurant()
print("\nресторан 3")
rest3.describe_restaurant()
