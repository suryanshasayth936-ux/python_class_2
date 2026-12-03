import pandas as pd

path = "/Users/suryanshasayth/Pgms/Python/Lectures/3rd_Dec/sample pdf/student_marks_100.xlsx"
df = pd.read_excel(path)
print(df)


print(dir(pd))
sheets = pd.read_excel(path, sheet_name=None)

#Display all sheet names
print(sheets.keys())

