import pandas as pd
import os
from  dotenv import load_dotenv


load_dotenv()

storage_options ={
    'account_name': 'urbancityst',
    'account_key': os.getenv('ACCOUNT_KEY')
}

# Check environment variable
print(f"Account key loaded:", storage_options["account_key"] is not None)
print(f"Account key length:", len(storage_options["account_key"]) if storage_options["account_key"] else 0)

def transform():
    source_url = 'az://bronze/urban.csv'
    target_url = 'az://silver/urban.parquet' # Target_url is where you want to load the data after the csv file is being transformed
    # It is advisable to change the csv file to parquet format because it is more optimized for data enegineering than csv

    df = pd.read_csv(source_url, 
                     storage_options=storage_options)

    df_refined= df.rename(columns={
        "Created Date": "created_date",
        "Closed Date": "closed_date",
        "Problem (formerly Complaint Type)": "problem",
        "Problem Detail (formerly Descriptor)": "problem_detail",
        "Location Type": "location_type",
        "Incident Address": "incident_address",
        "City": "city",
        "Borough": "borough",
        "Latitude": "latitude",
        "Longitude": 'longitude'
            })

    df_refined.to_parquet(
        target_url,
        storage_options= storage_options,
        compression = 'snappy',
        index=False
    )

    print(f"Data loaded to {target_url}")

    return df_refined

if __name__ == "__main__":
    transform()