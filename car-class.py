import random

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

#car=Car("ABC-123",142 )

#For fourth (4th) questions

cars_list = []
for i in range(1, 11):
    registration_number = f"ABC-{i}"
    maximum_speed = random.randint(100, 200)
    car = Car(registration_number, maximum_speed)
    cars_list.append(car)


while True:
    for car in cars_list:
        car.accelerate(random.randint(-10, 15))
        car.drive(1)

        if car.travelled_distance >= 10000:
            break
    else:
        continue
    break

# print result
print("Reg       Max    Speed   Distance")

for car in cars_list:
    print(f"{car.registration_number:7} {car.maximum_speed:5} {car.current_speed:7} {car.travelled_distance:10.2f}")


#For third (3rd) questions
# car.accelerate(60)
# car.drive(1.5)
# print("Distance:", car.travelled_distance)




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

