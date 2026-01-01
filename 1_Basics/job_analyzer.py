def calculate_salary(base_salary,bonus_rate=0.1): 
    '''
    Calculates the total Salary based on the base salary and bonus rate.

    Args:
        base_salary (float): The base Salary.
        bonus_rate (float): The bonus rate. Default is 0.1 (10%).
    Returns:
        float: The total salary.
    '''
    return base_salary * (1 + bonus_rate)

def calculate_bonus(total_salary,base_salary):
    '''
    It Calculates the bonus rate based on the total salary and base salary. 
    '''
    return (total_salary - base_salary) / base_salary