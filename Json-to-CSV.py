import json 
import csv

if __name__ == "__main__":

    try:
        
        # Read JSON file
        with open ('input.json' ,'r', encoding='utf-8') as f:
            data = json.load(f) # directly loads it as a python object

            if not isinstance(data,list) or not data:
                raise ValueError("JSON must be a non-empty list of objects. ")
            
            # Open CSV file for writing 
            with open('output.csv' , 'w', newline='',encoding='utf-8') as f:
                writer = csv.DictWriter(f, fieldnames=data[0].keys())

                # Write Header
                writer.writeheader()

                # Write all rows
                writer.writerows(data)

            print("✅ CSV file 'output.csv' created successfully. ")    
    except Exception as ex:
        print(f'❌ Error: {ex}')

