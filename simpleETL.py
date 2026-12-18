import requests
import os

# --------------- 1st Part: Extract Data ---------------
def extract_data(api_url):
    response = requests.get(api_url)
    if response.status_code==200: # if success (200 HTTP response)
        return response.json() # return JSON-parsed response
    else:
        raise Exception(f"Unable to extract, error: {response.status_code}")

# --------------- 2nd Part: Transform Data ---------------
import pandas as pd

def transform_data(raw_json_data):
    
    df = pd.DataFrame(raw_json_data) # framing the data

    # 1st transformation: Remove all duplicates
    df = df.drop_duplicates()

    # 2nd transformation: handling nulls or missing values
    df = df.fillna({"title" : "Untitled"})

    # 3rd transformation: create Title Length column from Title column
    df["title_length"] =  df["title"].astype(str).str.len()

    transformed_df = df[["id","title","title_length"]]
    return transformed_df

# --------------- 3rd Part: Load Data ---------------
import sqlite3 
def load_data(dataFrame, db=os.environ.get("DB_PATH", "ETL_pipeline.db"), table_name="cleaned_tables"):
    conn = sqlite3.connect(db)
    dataFrame.to_sql(table_name, conn, if_exists ='replace', index=False)
    conn.close()

# --------------- 4rd Part: Put it all together ---------------
def run_etl_pipeline():
    # API_URL = "https://typicode.com"
    API_URL = "https://jsonplaceholder.typicode.com/posts"

    jsonReponse = extract_data(API_URL) # 1st

    dataFrame = transform_data(jsonReponse) # 2nd

    load_data(dataFrame) # 3rd 

    print("ETL Pipeline completed")

# --------------- Main ---------------
if __name__ == "__main__":
    run_etl_pipeline()