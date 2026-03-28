class Phone:
    def make_call(self, target_number):
        return f"Телефоную на номер {target_number}..."

class Camera:
    def __init__(self, resolution):
        self.resolution = resolution
    def take_photo(self):
        return f"Роблю фото у якості {self.resolution} Мп."

class SmartCamera(Phone, Camera):
    def __init__(self, brand, resolution):
        Phone.__init__(self)
        Camera.__init__(self, resolution)
        self.brand = brand

    def show_all_features(self):
        print(f"Пристрій бренду: {self.brand}")
        print(self.make_call("+380123456789"))
        print(self.take_photo())

my_gadget = SmartCamera("Samsung",  108)

my_gadget.show_all_features()