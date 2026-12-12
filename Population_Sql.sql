--Create table for dataset
USE PortfolioProject;
GO

CREATE TABLE Population_Malaysia (
	population_id INT PRIMARY KEY,
	age_starts INT,
	sex VARCHAR(255),
	date DATE,
	ethnicity VARCHAR(255),
	"population('000)" FLOAT
)

--Only use this to wipe out data first
TRUNCATE TABLE Population_Malaysia

--Check datatype
Select *
FROM INFORMATION_SCHEMA.COLUMNS
WHERE TABLE_NAME = 'Population_Malaysia'

--Test if table have data
SELECT TOP 10 *
FROM PortfolioProject..Population_Malaysia
ORDER BY 6 DESC

--Check unique Values
SELECT DISTINCT sex
FROM PortfolioProject..Population_Malaysia

SELECT DISTINCT age_starts
FROM PortfolioProject..Population_Malaysia

SELECT DISTINCT ethnicity
FROM PortfolioProject..Population_Malaysia

--Check which age group has the highest average population
SELECT age_starts, AVG("population('000)") As Average_Population
FROM PortfolioProject..Population_Malaysia
GROUP BY age_starts
ORDER BY 2 DESC

--Check the highest and lowest
SELECT YEAR(date) AS year, age_starts, ethnicity, sex, [population('000)]
FROM PortfolioProject..Population_Malaysia
WHERE [population('000)] = (SELECT MAX([population('000)]) FROM PortfolioProject..Population_Malaysia)

SELECT YEAR(date) AS year, age_starts, ethnicity, sex, [population('000)]
FROM PortfolioProject..Population_Malaysia
WHERE [population('000)] = (SELECT MIN([population('000)]) FROM PortfolioProject..Population_Malaysia)

--Check the average distribution of population based on ethnnicity
SELECT TOP 8 ethnicity, SUM([population('000)])/ NULLIF((SELECT SUM([population('000)]) FROM PortfolioProject..Population_Malaysia),0)*100 AS percentage
FROM PortfolioProject..Population_Malaysia
GROUP BY ethnicity
ORDER BY AVG([population('000)])

--Check the growth Percentage based on years
SELECT
    YEAR(date) as year,
    SUM([population('000)]) AS TotalPopulationThousands,
    LAG(SUM([population('000)]), 1) OVER (ORDER BY YEAR(date)) AS PreviousYearPopulation,
    (SUM([population('000)]) - LAG(SUM([population('000)]), 1) OVER (ORDER BY YEAR(date))) /
        NULLIF(LAG(SUM([population('000)]), 1) OVER (ORDER BY YEAR(date)), 0) * 100 AS GrowthPercentage
FROM PortfolioProject..Population_Malaysia
GROUP BY YEAR(date)
ORDER BY YEAR(date)

--Check the sex ratio over the years
SELECT
    YEAR(date) as year,
    SUM(CASE WHEN sex = 'Male' THEN [population('000)] ELSE 0 END) AS MalePopulation,
    SUM(CASE WHEN sex = 'Female' THEN [population('000)] ELSE 0 END) AS FemalePopulation,
    (SUM(CASE WHEN sex = 'Male' THEN [population('000)] ELSE 0 END) * 100.0 /
     NULLIF(SUM(CASE WHEN sex = 'Female' THEN [population('000)] ELSE 0 END), 0)) AS MaleToFemaleRatio
FROM Population_Malaysia
GROUP BY YEAR(date)
ORDER BY YEAR(date)

