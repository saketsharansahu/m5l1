class vehicle:
    def __init__(self, max_speed, mileage):
        self.max_speed = max_speed
        self.mileage = mileage

modex = vehicle(240, 18)
print("the max speed is :", modex.max_speed)
print("the mileage is :", modex.mileage)
