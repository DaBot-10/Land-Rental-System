# Writes land data to the specified file.
# file_name (str): The name of the file to write to.
# land_data (list): A list of tuples representing land data.
def write_land_data(file_name, land_data):
    with open(file_name, 'w') as file:
        for land_info in land_data:
            file.write(','.join(land_info) + '\n')
