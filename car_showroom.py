# -*- coding: utf-8 -*-
"""
Created on Thu Sep 11 18:50:04 2025
@author: Zeelo
"""

import pandas as pd

class CarNotAvailable(Exception):
    def __init__(self, msg="Car not available"):
        super().__init__(msg)

class AccessDenied(Exception):
    def __init__(self, msg="Access denied due to low salary"):
        super().__init__(msg)

class Car:
    def __init__(self, brand, model, color, year, price, features):
        self.brand = brand
        self.model = model
        self.color = color
        self.year = year
        self.price = price
        self.features = features
    
    def get_details(self):
        return {
            "Brand": self.brand,
            "Model": self.model,
            "Color": self.color,
            "Year": self.year,
            "Price": self.price,
            "Features": ", ".join(self.features) 
        }

class User:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

class Showroom:
    def __init__(self, name):
        self.name = name
        self.cars = []
        self.user = None   # active user

    def set_user(self, user):
        self.user = user
        print(f"User {user.name} with salary ₹{user.salary:,.2f} logged in.")

    def add_car(self, car):
        self.cars.append(car)
        print(f"{car.brand} {car.model} has been added to the showroom.")

    def view_cars(self):
        if not self.cars:
            print("No cars available in the showroom.")
            return
        car_data = [car.get_details() for car in self.cars]  
        df = pd.DataFrame(car_data)
        print("\nAvailable Cars in Showroom:")
        print(df)

    def display_cars_details(self, model): 
        if not self.user:
            print("No user logged in.")
            return
        if self.user.salary < 100000:
            raise AccessDenied("Users with salary less than ₹1,00,000 cannot view car details.")
        
        for car in self.cars:
            if car.model.lower() == model.lower():
                print("\nCar details:")
                for k, v in car.get_details().items():
                    print(f"{k}: {v}")
                return
        print("No available model")

    def sell_car(self, model):
        for car in self.cars:
            if car.model.lower() == model.lower():
                self.cars.remove(car)
                print(f"Brand: {car.brand}, Model: {car.model} has been sold")
                return
        raise CarNotAvailable(f"{model} is not available in the showroom.")

if __name__ == "__main__":
    showroom = Showroom("Car Showroom")

    while True:
        print("\n==== Car Showroom Menu ===")
        print("1. Login / Set User")
        print("2. View available cars")
        print("3. Display details of a car")
        print("4. Buy a car (Add to showroom)")
        print("5. Sell a car")
        print("6. Exit ")

        choice = input("Enter your choice (1-6): ")

        if choice == "1":
            name = input("Enter your name: ")
            salary = float(input("Enter your salary: "))
            user = User(name, salary)
            showroom.set_user(user)

        elif choice == "2":
            showroom.view_cars()

        elif choice == "3":
            model = input("Enter the car model to view details: ")
            try:
                showroom.display_cars_details(model)
            except AccessDenied as e:
                print(f"Error: {e}")

        elif choice == "4":
            brand = input("Enter car brand: ")
            model = input("Enter car model: ")
            color = input("Enter car color: ")
            year = input("Enter car year: ")
            price = float(input("Enter a price: "))
            features = input("Enter features (comma separated): ").split(",")
            features = [f.strip() for f in features]
            new_car = Car(brand, model, color, year, price, features)
            showroom.add_car(new_car)

        elif choice == "5":
            model = input("Enter the car model to sell: ")
            try:
                showroom.sell_car(model)
            except CarNotAvailable as e:
                print(f"Error: {e}")

        elif choice == "6":
            print("Exiting... Goodbye!")
            break

        else:
            print("Invalid choice")
