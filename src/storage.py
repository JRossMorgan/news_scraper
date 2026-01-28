import pandas as pd
import os

def save_to_spreadsheet(data: list[dict], filename: str):
    """
    Saves the list of news dictionaries to a spreadsheet.
    
    Args:
        data: List of data dictionaries.
        filename: Output filename (should end in .csv, .xlsx, etc.)
    """
    if not data:
        print("No data to save.")
        return

    df = pd.DataFrame(data)
    
    # Ensure directory exists
    output_dir = os.path.dirname(filename)
    if output_dir and not os.path.exists(output_dir):
        os.makedirs(output_dir)

    try:
        if filename.endswith(".csv"):
            df.to_csv(filename, index=False)
            print(f"Saved {len(df)} records to CSV: {filename}")
        elif filename.endswith(".xlsx"):
            # Requires openpyxl installed
            df.to_excel(filename, index=False)
            print(f"Saved {len(df)} records to Excel: {filename}")
        else:
            # Default to CSV if unknown
            print(f"Unknown extension for {filename}, defaulting to CSV.")
            df.to_csv(filename + ".csv", index=False)
            print(f"Saved {len(df)} records to CSV: {filename}.csv")
            
    except Exception as e:
        print(f"Error saving file: {e}")
