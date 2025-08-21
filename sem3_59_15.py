# Q15 15. Write a Python program for a Car Show room that sells cars of different brans of different price.
# Consider all features of a car and develop an OOP program that has following functionalities:
# 1. View the currently available cars in the showrroom
# 2. Display details of a car
# 3. Sell a car
# 4. Buy a car


class Vehicle:
    def __init__(self, brand, model, price, year):
        self.brand = brand
        self.model = model
        self.price = price
        self.year = year

    def display_basic_info(self):
        return f"Brand: {self.brand}, Model: {self.model}, Year: {self.year}, Price: {self.price} ₹"


class Car(Vehicle):
    def __init__(self, brand, model, price, year, color, fuel_type):
        super().__init__(brand, model, price, year) 
        self.color = color
        self.fuel_type = fuel_type

    def display_details(self):
        return (f"{self.display_basic_info()}, Color: {self.color}, Fuel: {self.fuel_type}")


# Showroom Class
class Showroom:
    def __init__(self):
        self.cars = []

    def view_cars(self):
        if not self.cars:
            print("No cars available in the showroom.")
        else:
            print("\nAvailable Cars:")
            for i, car in enumerate(self.cars, start=1):
                print(f"{i}. {car.brand} {car.model} ({car.year}) - {car.price} ₹")

    def display_car_details(self, index):
        try:
            car = self.cars[index]
            print("\nCar Details:")
            print(car.display_details())
        except IndexError:
            print("Invalid car selection! Please choose a valid index.")

    def sell_car(self, index):
        try:
            car = self.cars.pop(index)
            print(f"Car Sold: {car.brand} {car.model} ({car.year}) for {car.price} ₹")
        except IndexError:
            print("Car not available. Invalid index!")

    def buy_car(self, car):
        if not isinstance(car, Car):
            raise TypeError("Only Car objects can be added to the showroom.")
        self.cars.append(car)
        print(f"Car Bought: {car.brand} {car.model} ({car.year}) added to showroom.")


if __name__ == "__main__":
    showroom = Showroom()

    while True:
        print("\n===== Car Showroom Menu =====")
        print("1. View Cars")
        print("2. Display Car Details")
        print("3. Buy Car")
        print("4. Sell Car")
        print("5. Exit")

        try:
            choice = int(input("Enter your choice (1-5): "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        match choice:
            case 1:
                showroom.view_cars()

            case 2:
                showroom.view_cars()
                try:
                    idx = int(input("Enter car index to view details: ")) - 1
                    showroom.display_car_details(idx)
                except ValueError:
                    print("Invalid input! Enter a number.")

            case 3:
                try:
                    brand = input("Enter Car Brand: ")
                    model = input("Enter Car Model: ")
                    price = int(input("Enter Price (₹): "))
                    year = int(input("Enter Year: "))
                    color = input("Enter Color: ")
                    fuel = input("Enter Fuel Type: ")

                    new_car = Car(brand, model, price, year, color, fuel)
                    showroom.buy_car(new_car)
                except ValueError:
                    print("Invalid input! Price and Year must be numbers.")

            case 4:
                showroom.view_cars()
                try:
                    idx = int(input("Enter car index to sell: ")) - 1
                    showroom.sell_car(idx)
                except ValueError:
                    print("Invalid input! Enter a number.")

            case 5:
                print("Exiting Showroom. Thank you!")
                break

            case _:
                print("Invalid choice! Please select between 1 and 5.")

