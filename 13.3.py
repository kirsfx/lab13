class Restaurant:
    def __init__(self, restaurant_name, cuisine_type, rating=3):
        self.restaurant_name=restaurant_name
        self.cuisine_type=cuisine_type
        self.rating=rating
    def describe_restaurant(self):
        print(f"Ресторан называется {self.restaurant_name}")
        print(f"Тип кухни {self.cuisine_type}")
        print(f"Рейтинг {self.rating}")
    def open_restaurant(self):
        print(f"{self.restaurant_name} открыт!")
    def update_rating(self, newrate):
        self.rating=newrate
        print(f"Рейтинг ресторана {self.restaurant_name} обновлен на {self.rating}")


newrest=Restaurant("Папа Миша","Русская", 5)


newrest.describe_restaurant()
newrest.open_restaurant()
newrest.update_rating(4)



