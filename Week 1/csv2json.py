import csv
import json

data = {}
with open(r"C:\Users\HP\OneDrive\Desktop\AITraining\roymoinak\file.csv",'r') as file:
    reader = csv.reader(file)
    for line in reader:
        key,value = line
        data[key] = value

with open("newfile.json",'w') as f:
    json.dump(data,f,indent=4)
