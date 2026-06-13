import pandas as pd

data = {
    'EmployeeID': [1, 2, 3, 4, 5],
    'Department': ['HR', 'IT', 'Finance', 'IT', 'HR'],
    'Salary': [30000, 50000, 45000, 60000, 35000],
    'Attrition': ['Yes', 'No', 'Yes', 'No', 'Yes']
}

df = pd.DataFrame(data)

print("Employee Attrition Analysis")
print(df)

attrition_count = df['Attrition'].value_counts()

print("\nAttrition Summary:")
print(attrition_count)