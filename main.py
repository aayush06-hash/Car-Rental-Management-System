from datetime import datetime
from pathlib import Path

class Car :
    def __init__(self , name , parent_brand , mileage , rate_perhr , fact):
        self.name = name
        self.parent_brand = parent_brand
        self.mileage = mileage
        self.rate_perhr  = rate_perhr
        self.fact = fact

    def car_attributes(self):
        print("Name =", self.name)
        print("Parent_brand =" , self.parent_brand)
        print("Mileage =", self.mileage)
        print("Rate_perhr =", self.rate_perhr)
        print("Fact =", self.fact)              

cars = [
    Car("Scorpio"  , "Mahindra" , 15 , 300 , "A rugged SUV with a cult following in India." ) ,
    Car("Swift" , "Maruti Suzuki" , 22 , 200 , "India's favourite fun-to-drive hatchback." ) ,
    Car("Creta" , "Hyundai" , 18 , 300 , "The SUV that redefined the compact SUV segment." ) ,
    Car("Thar" , "Mahindra" , 14 , 350 , "The Thar was born where the road ends." )
]

print("----------------------------BEGINNER DETAILS----------------------------")
def beginner_details():
    customer_name = input("Enter your name :")

    while customer_name.strip() == "":
        print("Name cannot be empty.")
        customer_name = input("Enter your name :")

    mobile_no = input("Enter your mobile no. :")

    while len(mobile_no) != 10 or not mobile_no.isdigit():
        print("Invalid mobile number.")
        mobile_no = input("Enter your mobile no. :")

    license_no = input("Enter your license number :").strip().upper()

    while license_no == "":
        print("This field is mandatory")
        license_no = input("Enter your license no. :").strip().upper() 

    return customer_name , mobile_no , license_no
customer_name , mobile_no , license_no = beginner_details()


import random
cust_id = "CUST" + str(random.randint(1000,9999))
print("=================================================================")
print("Registration Successful !")
print("\nWelcome" , customer_name , ".")
print("Your Customer ID is :" , cust_id)
print("\nPlease save this ID. You will need it for future bookings.")

def show_menu():
    print("\n-----------------MAIN MENU-------------------")
    print("Available Cars:")

    for i,car in enumerate(cars, start=1):
        print(i,car.name)

show_menu()

print("--------------------THE CAR--------------------")

while True:
    try:
        choice = int(input("Enter your choice:"))

        if 1 <= choice <= len(cars):
            break
        else:
            print("Invalid choice. Select a car from the menu.")

    except ValueError:
        print("Please enter a valid number.")

selected_car = cars[choice - 1]
selected_car.car_attributes()   

def personal_details():
    print("\n----------------------PERSONAL DETAILS---------------------")

    while True :
        try :
            age = int(input("Enter your age:"))

            if age >= 18 :
                break
            else :
                print("Minimum age is 18")
        except ValueError:
            print("Please enter a valid number")

    return age
age = personal_details()    

def rent_details():
    print("\n---------------RENT DETAILS--------------")
    
    pickup = input("Enter pickup location :")

    while pickup.strip() == "":
        print("Pickup location cannot be empty.")
        pickup = input("Enter pickup location :")

    destination = input("Enter destination :")

    while destination.strip() == "":
        print("Destination cannot be empty.")
        destination = input("Enter destination :")

    while True:
        try:
            hours = int(input("For how many hours do you need the car? "))

            if hours > 0:
                break
            else:
                print("Rental hours must be greater than zero.")

        except ValueError:
            print("Please enter a valid number.")

    while True:
        date = input("Enter booking date (DD/MM/YY):")

        try:
            booking_date = datetime.strptime(date, "%d/%m/%y").date()

            if booking_date >= datetime.today().date():
                break
            else:
                print("Booking date cannot be in the past.")

        except ValueError:
            print("Invalid date. Please use DD/MM/YY.")

    while True:
        time = input("Enter pickup time (HH:MM):")

        try:
            datetime.strptime(time, "%H:%M")
            break

        except ValueError:
            print("Invalid time. Please use HH:MM.") 

    return pickup , destination , hours , date , time 
pickup , destination , hours , date , time = rent_details()


print("----------------------FUEL POLICY--------------------")
print("Fuel policy : \n1.Full Tank (Extra ₹1000)\n2.Half Tank (Extra ₹500)")

while True:
    try:
        fuel = int(input("Enter fuel option: "))

        if fuel == 1:
            fuel_cost = 1000
            fuel_type = "Full Tank"
            break

        elif fuel == 2:
            fuel_cost = 500
            fuel_type = "Half Tank"
            break

        else:
            print("Please select option 1 or 2.")

    except ValueError:
        print("Please enter a valid number.")

print("---------------------INSURANCE--------------------")
print("Add Insurance ? \n1.Yes (+₹300) \n2.No")

while True:
    try:
        insurance = int(input("Enter your choice: "))

        if insurance == 1:
            insurance_cost = 300
            insurance_type = "Yes"
            break

        elif insurance == 2:
            insurance_cost = 0
            insurance_type = "No"
            break

        else:
            print("Please select option 1 or 2.")

    except ValueError:
        print("Please enter a valid number.")   

print("\n--------------FARE---------------") 

base_fare = selected_car.rate_perhr * hours    

sub_total = base_fare + fuel_cost + insurance_cost
gst = round(sub_total * 0.18, 2)
total = round(sub_total + gst, 2)
print("Fuel Policy :", fuel_type)
print("Insurance :" , insurance_type)    

print("-----------------------------------------------------------------")
print("The base fare is :" , base_fare)
print("The gst is :" , gst)
print("The fuel type and fuel cost is :" , fuel_type , "and" ,fuel_cost)
print("Insurance :" , insurance_type)
print("The total fare (incl. gst and incl. fuel) :" ,total) 

def payment_details():

    print("------------------PAYMENT DETAILS------------------")

    print("Payment : \n1.UPI\n2.Net Banking\n3.Card\n4.Cash")

    payments = {
        1:"UPI",
        2:"Net Banking" ,
        3:"Card" ,
        4:"Cash"
    }

    while True:
        try:
            choice = int(input("Enter a payment choice:"))

            if choice in payments :
                return payments[choice]
            else:
                print("Please select a number between 1 and 4.")
        except ValueError :
            print("Please enter a valid choice")

payments = payment_details()
receipt_no = "RCT" + str(random.randint(200000, 999999))
print("Payment method selected successfully.")

while True:
    confirm = input("Do you want to confirm your booking? (yes/no): ").lower()

    if confirm == "yes":
        print("Booking confirmed!")
        break

    elif confirm == "no":
        print("Booking cancelled.")
        exit()

    else:
        print("Please enter yes or no.")

def save_booking():

    booking_file = Path(__file__).resolve().parent / "bookings.txt"
    try:
        with open(booking_file, "a") as file:
            file.write("\n")
            file.write("===========================\n\n")

            file.write(f"Customer: {customer_name}\n")
            file.write(f"Customer ID: {cust_id}\n")
            file.write(f"Receipt Number: {receipt_no}\n")
            file.write(f"Mobile: {mobile_no}\n")
            file.write(f"Age: {age}\n")
            file.write(f"License Number: {license_no}\n")

            file.write(f"Car: {selected_car.name}\n")
            file.write(f"Pickup: {pickup}\n")
            file.write(f"Destination: {destination}\n")
            file.write(f"Booking Date: {date}\n")
            file.write(f"Pickup Time: {time}\n")
            file.write(f"Rental Hours: {hours}\n")

            file.write(f"Fuel Policy: {fuel_type}\n")
            file.write(f"Fuel Cost: {fuel_cost}\n")
            file.write(f"Insurance: {insurance_type}\n")
            file.write(f"Insurance Cost: {insurance_cost}\n")

            file.write(f"Base Fare: {base_fare}\n")
            file.write(f"GST: {gst}\n")
            file.write(f"Payment Method: {payments}\n")
            file.write(f"Total Amount: {total}\n")

            file.write("===========================\n\n")

        return True

    except OSError:
        print("Error: Unable to save booking details.") 
        return False   

booking_saved = save_booking()

if booking_saved:
    print("Booking details saved successfully!")
else:
    print("Booking could not be completed.")

def receipt():
    print("==================RECEIPT==================")

    print("Receipt Number :" , receipt_no)
    print("Customer ID :" , cust_id)
    print("Customer :" , customer_name) 
    print("Mobile Number :", mobile_no) 
    print("Age :", age) 
    print("License Number :", license_no)

    print("--------------------------------------------")

    print("Car :", selected_car.name)
    print("Brand :", selected_car.parent_brand)

    print("--------------------------------------------")

    print("Pickup :", pickup)
    print("Destination :", destination)

    print("Booking Date :", date)
    print("Pickup Time :", time)

    print("--------------------------------------------")

    print("Hours :", hours)
    print("Base Fare : ₹", base_fare)
    print("Fuel cost is :" , fuel_cost)
    print("Insurance :" , insurance_type ,"(+"  ,insurance_cost , ")")
    print("GST (18%) : ₹", gst)

    if fuel == 1:
        print("Fuel Policy : Full Tank (+₹1000)")
    else:
        print("Fuel Policy : Half Tank (+₹500)")

    print("--------------------------------------------")
 
    print("Payment Method :", payments)
    print("Payment Status : Not Processed (Simulation Only)")
    print("Total Amount : ₹", total)

    print("--------------------------------------------")
    print("Thank you for choosing our service!")
    print("Have a safe journey.")
    print("============================================")

if booking_saved :
    receipt()

    



     



        
                 
           


            


             
       


       





        


