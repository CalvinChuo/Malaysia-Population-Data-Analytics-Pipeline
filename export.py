import os
import re
import csv
from sqlalchemy import create_engine, text, inspect
from dotenv import load_dotenv

load_dotenv()

#Change view name into filename
def sanitize_filename(name):
    return re.sub(r'[\\/*?:"<>|]', "", name).replace(" ", "_")

#Exporting the views
def export_views_to_csv(server, database, username, password, output_dir='./csv_output'):
    try:
        #Connect to SQL server
        #Create an engine
        engine = create_engine(
            f"mssql+pyodbc:///?driver=ODBC+Driver+17+for+SQL+Server&server={server}&database={database}&uid={username}&pwd={password}",
            connect_args={"timeout": 30}
        )

        with engine.connect() as connection:
            #Get all views in the database
            view_query = text("""
                SELECT SCHEMA_NAME(schema_id) AS schema_name,
                       name AS view_name
                FROM sys.views
                WHERE type = 'V'
            """)
            views = connection.execute(view_query).fetchall()

            for schema_name, view_name in views:
                try:
                    #Get all data from the view
                    select_query = text(f"SELECT * FROM [{schema_name}].[{view_name}]")
                    result_proxy = connection.execute(select_query)

                    #Get the columns
                    if hasattr(result_proxy, 'cursor'):
                        fieldnames = [desc[0] for desc in result_proxy.cursor.description]
                    else:
                        inspector = inspect(connection)
                        columns = inspector.get_columns(table_name=f"{schema_name}.{view_name}")
                        fieldnames = [col['name'] for col in columns]

                    #Change the view name into suitable filename
                    safe_view_name = sanitize_filename(view_name)
                    csv_filename = os.path.join(output_dir, f"{safe_view_name}.csv")

                    with open(csv_filename, 'w', newline='', encoding='utf-8') as csv_file:
                        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)
                        writer.writeheader()

                        #Process each row properly
                        for row in result_proxy:
                            #Handle list/tuple rows by creating a dictionary
                            if isinstance(row, (list, tuple)):
                                row_dict = dict(zip(fieldnames, row))
                                writer.writerow(row_dict)
                            elif hasattr(row, '_mapping'):
                                writer.writerow(dict(row._mapping))
                            else:
                                try:
                                    #Try to convert to dictionary if possible
                                    row_dict = {field: getattr(row, field) for field in fieldnames}
                                    writer.writerow(row_dict)
                                except (AttributeError, TypeError):
                                    print(f"Skipping problematic row in view '{schema_name}.{view_name}'")
                                    continue

                    print(f"Successfully exported view '{schema_name}.{view_name}'")

                except Exception as e:
                    print(f"Error exporting view '{schema_name}.{view_name}': {str(e)}")

    except Exception as e:
        print(f"Connection error: {str(e)}")
    finally:
        if 'engine' in locals():
            engine.dispose()

export_views_to_csv(
    server=os.getenv('SERVICE_NAME'),
    database=os.getenv('DATABASE_NAME'),
    username=os.getenv('UID'),
    password=os.getenv('PWD'),
    output_dir='./analysis'
)
