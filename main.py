# main.py
import os
from read import read_land_data
from write import write_land_data
from operation import rent_land, return_land, validate_kitta_numbers
from datetime import datetime, timedelta

LAND_FILE = "land_data.txt"

BILLS_FOLDER = "bills"
RENT_FOLDER = os.path.join(BILLS_FOLDER, "rent")
RETURN_FOLDER = os.path.join(BILLS_FOLDER, "return")

# Ensure bills, rent, and return folders exist
for folder in [BILLS_FOLDER, RENT_FOLDER, RETURN_FOLDER]:
    if not os.path.exists(folder):
        os.makedirs(folder)

# Display available lands from land data.
# land_data (list): A list of tuples representing land data.
def display_available_lands(land_data):
    print("Available Lands:")
    for land_info in land_data:
        if land_info[-1].strip() == 'Available':
            print("Kitta Number:", land_info[0])
            print("City/District:", land_info[1])
            print("Land Faced:", land_info[2])
            print("Area (Anna):", land_info[3])
            print("Price (NPR):", land_info[4])
            print("===========================")
            
def display_rented_lands(land_data):
    print("Rented Lands:")
    for land_info in land_data:
        if land_info[-1].strip() == 'Not Available':
            print("Kitta Number:", land_info[0])
            print("City/District:", land_info[1])
            print("Land Faced:", land_info[2])
            print("Area (Anna):", land_info[3])
            print("Price (NPR):", land_info[4])
            print("===========================")

def main():
    while True:
        land_data = read_land_data(LAND_FILE)
        action = input("Enter 'rent' to rent a land, 'return' to return a rented land, or 'exit' to exit: ")
        
        if action == 'rent':
            display_available_lands(land_data)
            kitta_numbers = input("Enter the kitta numbers of the lands to rent (comma-separated): ").split(',')
            
            # Validate the kitta numbers
            if not validate_kitta_numbers(land_data, kitta_numbers):
                continue  # Skip to the next iteration if validation fails
            
            customer_name = input("Enter your name: ")
            while True:
                try:
                    rent_duration = int(input("Enter the duration of rent (in months): "))
                    break
                except:
                    print("Enter the duration in numeric value")
            
            # Rent all selected lands
            rented_info = rent_land(land_data, kitta_numbers, customer_name, rent_duration)
            if rented_info:
                print("Lands rented successfully!")                
                rent_invoice = os.path.join(RENT_FOLDER, f"{datetime.now().strftime('%Y%m%d%H%M%S')}_rent_invoice.txt")
                with open(rent_invoice, 'w') as file:
                    file.write(f"Customer Name: {rented_info[0]}\n")
                    file.write("Rented Lands:\n")
                    for land in rented_info[1]:
                        file.write(f"  Kitta Number: {land[0]}, City/District: {land[1]}, Land Faced: {land[2]}, Area (Anna): {land[3]}, Rent Amount: NPR {land[4]}\n")
                    file.write(f"Date and Time of Rent: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                    file.write(f"Duration of Rent: {rented_info[2]} months\n")
                    file.write(f"Total Amount: NPR {rented_info[3]}\n")
                    write_land_data(LAND_FILE, land_data)
            else:
                print("Property with kitta number is not available\n\n")
        elif action == 'return':
            display_rented_lands(land_data)
            kitta_numbers = input("Enter the kitta numbers of the lands to return (comma-separated): ").split(',')
            
            # Validate the kitta numbers for returning
            if not validate_kitta_numbers(land_data, kitta_numbers, available_only=False):
                continue  # Skip to the next iteration if validation fails
            
            customer_name = input("Enter your name: ")
            while True:
                try:
                    days_late = int(input("Enter the number of days you were late in returning: "))
                    break
                except:
                    print("Please enter the days late value in number")
            return_date = datetime.now() - timedelta(days=days_late)
            
            # Return all selected lands
            returned_info = return_land(land_data, kitta_numbers, customer_name, days_late)
            if returned_info:
                print("Lands returned successfully!")
                return_invoice = os.path.join(RETURN_FOLDER, f"{datetime.now().strftime('%Y%m%d%H%M%S')}_return_invoice.txt")
                with open(return_invoice, 'w') as file:
                    file.write(f"Customer Name: {returned_info[0]}\n")
                    file.write("Returned Lands:\n")
                    total_refund_amount = 0
                    for land in returned_info[1]:
                        total_refund_amount += land[4] + land[5] 
                        file.write(f"  Kitta Number: {land[0]}, City/District: {land[1]}, Land Faced: {land[2]}, Area (Anna): {land[3]}, Fine: NPR {land[5]}, Rent Amount: NPR {land[4]}\n")
                    file.write(f"Expected Date for Return: {return_date.strftime('%Y-%m-%d')}\n")
                    file.write(f"Date and Time of Return: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                    file.write(f"Days Late: {days_late}\n")
                    file.write(f"Total Refund Amount: NPR {total_refund_amount}\n")
                write_land_data(LAND_FILE, land_data)

        elif action == 'exit':
            print("Exiting program.")
            break
        else:
            print("Invalid action. Please try again.")

if __name__ == "__main__":
    main()
