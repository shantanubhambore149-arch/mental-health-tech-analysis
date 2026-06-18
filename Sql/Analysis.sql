-- ================================================
-- Mental Health in Tech Survey - SQL Analysis
-- Dataset: OSMI Mental Health in Tech Survey 2016
-- ================================================


-- Query 1: Overall mental health treatment rate
SELECT 
    ROUND(100.0 * SUM(CASE WHEN sought_treatment = 1 THEN 1 ELSE 0 END) / COUNT(*), 2) AS treatment_pct
FROM mental_health_cleaned;


-- Query 2: Treatment rate by company size
SELECT 
    num_employees,
    ROUND(100.0 * SUM(CASE WHEN sought_treatment = 1 THEN 1 ELSE 0 END) / COUNT(*), 2) AS treatment_pct
FROM mental_health_cleaned
GROUP BY num_employees
ORDER BY treatment_pct DESC;


-- Query 3: Treatment rate by mental health benefits availability
SELECT 
    mental_health_benefits,
    ROUND(100.0 * SUM(CASE WHEN sought_treatment = 1 THEN 1 ELSE 0 END) / COUNT(*), 2) AS treatment_pct
FROM mental_health_cleaned
GROUP BY mental_health_benefits
ORDER BY