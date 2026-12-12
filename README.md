# Malaysia-Population-Data-Analytics-Pipeline
A simple data pipeline to extract data from public api to microsoft sql server. Queries were then done to do simple analytics to produce a visualized dashboard.
![](Analysis%20of%20Population%20in%20Malaysia%20(1980-2026).png)

Workflow of this project:
- Data Extraction  (api.py)
  - Use Python to request api available from data.gov.my
  - The data is stored onto a temporary dataframe then used to export as the first output.csv
 
- Data Processing  (clean.py)
  - Use Python Pandas to remove NULL values and duplicates
  - Change columns to their respective datatype
  - Remove overall values as those might confuse in analysis process
  - The final dataframe used to output as output_structured.csv
 
- Create table  (Population_Sql.sql)
  - Table is being created using SQL in Microsoft SQL Server. All datatypes and constraint is specified alongside 

- Loading to Server  (pipeline.py)
  - Server name and database name is first store as environment variable
  - Use pypyodbc library to connect to Microsoft SQL Server
  - After the connnect is successful, first perform a truncate table to make sure the table in SQL Server is empty before insert data
  - Bulk insert method is used to insert data into the table
 
- Analysis  (Population_Sql.sql)
  - SQL queries were carried out to find out the following questions
    - Which age group has the highest average population in Malaysia?
    - During year 1980-2026, which year, sex, ethnicity and age group has the highest population value ever?
    - During year 1980-2026, which year, sex, ethnicity and age group has the lowest population value ever?
    - What is the average distributioon of population of each ethnicity in Malaysia?
    - What is the growth percentage of Malaysia Population from year 1981-2026?
    - What is the poopulation ratio based on sex in Malaysia from year 1981-2026?
  - Views were created by the queries above (not shown in script)
 
- Extract views  (export.py)
  - Since tableau public is used to visualized the data, a python script is created to extract all views in the database
  - After connect to the server, a loop is used to loop through all views to extract columns from each
  - Perform SQL queries to select all from the views, then save all data as csv file
 
- Visualization (tableau)
  - Tableau public is use to create visualization for the data
  - LINK = https://public.tableau.com/app/profile/calvin.chuo.teck.hao/viz/AnalysisofPopulationinMalaysia1980-2026/Dashboard1
