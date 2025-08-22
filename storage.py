import pandas as pd
import sqlite3

def save_to_excel(data, filename="laptops.xlsx"):
    df = pd.DataFrame(data)
    df.to_excel(filename, index=False)

def save_to_db(data, db_name="laptops.db"):
    conn = sqlite3.connect(db_name)
    df = pd.DataFrame(data)
    df.to_sql("laptops", conn, if_exists="replace", index=False)
    conn.close()