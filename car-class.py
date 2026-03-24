class Car:
    def __init__(self, registration_number, maximum_speed):
        self.registration_number = registration_number
        self.maximum_speed = maximum_speed
        self.current_speed = 0
        self.travelled_distance = 0

    def accelerate(self, change_speed):
        self.current_speed += change_speed

        if self.current_speed > self.maximum_speed:
            self.current_speed = self.maximum_speed

        if self.current_speed < 0:
            self.current_speed = 0

    def drive(self, hours):
        self.travelled_distance += self.current_speed * hours

car=Car("ABC-123",142 )


#For third (3rd) questions
car.accelerate(60)
car.drive(1.5)

print("Distance:", car.travelled_distance)




#For second (2nd) questions
# car.accelerate(30)
# car.accelerate(70)
# car.accelerate(50)

#print("Current speed:", car.current_speed)

# car.accelerate(-200)

#print("Final speed:", car.current_speed)


#For the first (1st) questions
# print(car.registration_number)
# print(car.maximum_speed)
# print(car.current_speed)
# print(car.travelled_distance)

