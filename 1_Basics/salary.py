# __init__

# Calculate total_salary of base_salary * (1 + bonus_rate)
def calculate_salary(base_salary,bonus_rate=.1): # Allows us to set a default value for the bonus rate which can be altered  If you like
    return base_salary * (1 + bonus_rate)