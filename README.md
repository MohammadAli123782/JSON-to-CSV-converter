## JSON to CSV Converter

A simple Python script that converts JSON data into CSV format using Python’s built-in `csv` module.  
Supports any JSON list of objects and automatically creates CSV headers from JSON keys.

## Features
- ✅ Converts JSON (list of objects) to CSV
- ✅ Automatically generates CSV headers
- ✅ Handles UTF-8 encoding for international characters
- ✅ Properly formats special characters (e.g., commas inside text)
- ✅ Lightweight and easy to use

## Requirements
- Python 3.x

## Installation
Clone the repository or download the script:
```bash
git clone https://github.com/your-username/json-to-csv-converter.git
cd json-to-csv-converter
````

## Usage

1. Place your JSON file in the project folder and name it `input.json`.
2. Run the script:

```bash
python converter.py
```

3. The converted CSV file (`output.csv`) will be created in the same folder.

## Example

### Sample `input.json`

```json
[
  {
    "Name": "John Doe",
    "age": 30,
    "birthyear": 1995
  },
  {
    "Name": "Alice Smith",
    "age": 25,
    "birthyear": 2000
  }
]
```

### Output `output.csv`

```
Name,age,birthyear
John Doe,30,1995
Alice Smith,25,2000
```

## Error Handling

* If the JSON file is missing or empty, the script will print an error message.
* If the JSON is not a list of objects, it will raise an error.

## License

This project is licensed under the MIT License.


