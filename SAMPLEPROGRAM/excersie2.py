import  numpy as np
salary = np.array([25000,30000,35000,40000,45000])
average_salary = np.mean(salary)
print("Average Salary:", average_salary)    
highest_salary = np.max(salary)
print("Highest Salary:", highest_salary)
lowest_salary = np.min(salary)
print("Lowest Salary:", lowest_salary)
print("salary increase by 10%:", salary * 1.10)