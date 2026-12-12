import os
import pypyodbc as odbc
from dotenv import load_dotenv

load_dotenv()

#Bulk insert into table function
def bulk_insert(date_file,target_table):
    sql = f"""
        BULK INSERT {target_table}
        FROM '{date_file}'
        WITH
        (
            FORMAT='CSV',
            FIRSTROW = 2,
            FIELDTERMINATOR = ',',
            ROWTERMINATOR = '\\n'
        )
    """.strip()
    return sql


target_table = 'Population_Malaysia'

conn = odbc.connect(f"""
    Driver={{SQL Server}};
    Server={os.getenv('SERVICE_NAME')};
    Database={os.getenv('DATABASE_NAME')};
    # uid=<{os.getenv('UID')}>;
    # pwd=<{os.getenv('PWD')}>;
""".strip())
#print(conn)

cursor = conn.cursor()
path = r'C:\Users\Calvin\Documents\Python\Population_Malaysia\output_structured.csv'

try:
    with cursor:
        try:
            cursor.execute(f"SELECT 1 FROM {target_table} WHERE 1=0")
            print(f"Table {target_table} found - proceeding with truncation")

            cursor.execute("TRUNCATE TABLE " + target_table)
            conn.commit()
            print(f"Successfully truncated table {target_table}")

        except odbc.OperationalError as e:
            if "Invalid object name" in str(e):
                print(f"Warning: Table {target_table} does not exist, skipping truncation")
            else:
                print(f"Error checking/truncating table: {str(e)}")
                raise

        cursor.execute(bulk_insert(path, target_table))
        conn.commit()
        print('Dataset Load Successfully')

except Exception as e:
    print(f"Error occurred during data load: {str(e)}")
    try:
        conn.rollback()
        print('Transaction rolled back')
    except:
        pass 