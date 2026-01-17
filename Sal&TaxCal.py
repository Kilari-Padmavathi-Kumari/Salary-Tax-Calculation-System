import numpy as np

monthly_salary = np.array([25000, 30000, 28000, 35000])

print("Monthly Salary:", monthly_salary)

# Annual salary
annual_salary = monthly_salary * 12

# 10% increment
increment = annual_salary * 0.10
updated_salary = annual_salary + increment

# 5% tax
tax = updated_salary * 0.05
final_salary = updated_salary - tax

print("Final Salary after tax:", final_salary)
