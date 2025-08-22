# Reads land data from the specified file.
# file_name (str): The name of the file to read.
# Return list: A list of tuples representing land data. 
def read_land_data(file_name):
    land_data = []
    with open(file_name, 'r') as file:
        for line in file:
            land_info = line.strip().split(',')
            land_data.append(land_info)
    return land_data