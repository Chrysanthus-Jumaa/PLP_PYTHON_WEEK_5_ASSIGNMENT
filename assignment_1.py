class Electronics():
    def __init__(self,battery_capacity,rom,ram):
        self.battery_capacity = battery_capacity
        self.rom = rom
        self.ram = ram

    def display_battery_storage(self):
        return f"Battery capacity is {self.battery_capacity} mA."
    
elect1 = Electronics(7000,128,8)
# print(elect1.display_battery_storage())

class Laptop(Electronics):
    pass
    
desktop1 = Laptop(13000,512,16)
print(desktop1.display_battery_storage())