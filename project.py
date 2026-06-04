import pandas as pd

data = pd.read_csv("electrical_data.csv")

def detect_fault(row):
    if row['Voltage'] > 250 or row['Voltage'] < 200:
        return "FAULT"
    elif row['Current'] > 6:
        return "FAULT"
    else:
        return "NORMAL"

data['Status'] = data.apply(detect_fault, axis=1)

print(data)

print("\nStatus Count:")
print(data['Status'].value_counts())