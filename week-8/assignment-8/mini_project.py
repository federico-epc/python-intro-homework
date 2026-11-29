import csv

file_path = "data/messy_data.csv"		# Creating the variable for the path where the file is.

# Initializiing variables for the final report

clean_data = []
skipped_rows = []
rows_attempted = 0

# try/except block to prevent crashing due to FileNotFound

try:
    with open(file_path, "r", newline="") as file:

        reader = csv.DictReader(file)

        for row_number, row in enumerate(reader, start=1):
            rows_attempted += 1

	    # try block to catch Value and Key errors
            try:
                # Check for extra columns
                if None in row:
                    skipped_rows.append(
                        f"Row {row_number}: extra column detected — skipped"
                    )
                    continue

                # Extract expected fields
                name = row["name"]
                category = row["category"]
                amount = float(row["amount"])

                # Store successfully parsed rows
                clean_data.append({
                    "name": name,
                    "category": category,
                    "amount": amount
                })

            except ValueError as e:
                skipped_rows.append(
                    f"Row {row_number}: ValueError — {e}"
                )

            except KeyError as e:
                skipped_rows.append(
                    f"Row {row_number}: KeyError — missing column {e}"
                )

except FileNotFoundError:
    print(f"Error: File '{file_path}' not found.")
    

# Providing a summary and printing a report
rows_parsed = len(clean_data)
rows_skipped = len(skipped_rows)

print("=== CSV Report ===")
print(f"Rows attempted:  {rows_attempted}")
print(f"Rows parsed:     {rows_parsed}")
print(f"Rows skipped:    {rows_skipped}")

print("\nSkipped rows:")
for skipped in skipped_rows:
    print(f"  {skipped}")

print("\nClean data:")
for item in clean_data:
    print(
        f"  {item['name']} | {item['category']} | ${item['amount']:.2f}"
    )
