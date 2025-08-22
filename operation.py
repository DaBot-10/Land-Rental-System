# Rent a land and update the status in land data.
# land_data (list): A list of tuples representing land data. (Args)
# kitta_number (str): The kitta number of the land to rent. (Args)
# customer_name (str): The name of the customer renting the land. (Args)
# rent_duration (int): The duration of rent in months. (Args)
# tuple: A tuple containing the rented land information. (Return)
from datetime import datetime


def rent_land(land_data, kitta_numbers, customer_name, rent_duration):
    total_amount = 0
    rented_lands_info = []
    for kitta_number in kitta_numbers:
        for i, land_info in enumerate(land_data):
            if land_info[0] == kitta_number.strip() and land_info[-1].strip() == 'Available':
                rent_amount = int(land_info[3]) * int(land_info[4]) * rent_duration
                total_amount += rent_amount
                rented_lands_info.append((kitta_number, land_info[1], land_info[2], land_info[3], rent_amount))
                land_data[i][-1] = 'Not Available'
                break
    return (customer_name, rented_lands_info, rent_duration, total_amount)

# Return a rented land and update the status in land data.
# land_data (list): A list of tuples representing land data. (Args)
# kitta_numbers (list): A list of tuples representing kitta numbers of the land to return. (Args)
# customer_name (str): The name of the customer returning the land. (Args)
# days_late (int): The duration of rent in months. (Args)
# tuple: A tuple containing the returned land information. (Returns)
def return_land(land_data, kitta_numbers, customer_name, days_late):
    total_rent_amount = 0
    total_fine = 0
    returned_lands_info = []
    for kitta_number in kitta_numbers:
        for i, land_info in enumerate(land_data):
            if land_info[0] == kitta_number and land_info[-1] == 'Not Available':
                rent_amount = int(land_info[3]) * int(land_info[4])  # Convert string date to datetime
                months_late = days_late / 30
                if days_late > 0:
                    # Calculate fine based on days late
                    fine_per_day = rent_amount * 0.05  # 5% of total rent amount per day
                    fine = months_late * fine_per_day
                    total_fine += fine
                    print(f"Fine applied for returning land with kitta number {kitta_number}: NPR {fine}")
                returned_lands_info.append((kitta_number, land_info[1], land_info[2], land_info[3], rent_amount, total_fine if days_late > 0 else 0))
                land_data[i][-1] = 'Available'
                total_rent_amount += rent_amount
                break
    return (customer_name, returned_lands_info, total_rent_amount, total_fine)
        
# Validate the kitta numbers entered by the user.
# land_data (list): A list of tuples representing land data. (Args)
# kitta_numbers (list): A list of kitta numbers entered by the user. (Args)
# bool: True if all kitta numbers are valid and available, False otherwise. (Return)
def validate_kitta_numbers(land_data, kitta_numbers, available_only=True):
    status_to_check = 'Available' if available_only else 'Not Available'
    for kitta_number in kitta_numbers:
        if any(land_info[0] == kitta_number.strip() and land_info[-1].strip() == status_to_check for land_info in land_data):
            continue
        else:
            print(f"Land with kitta number {kitta_number.strip()} is either not available or invalid for {'' if available_only else 're'}turning.")
            return False
    return True

