-- 1: Applications by job
SELECT j.job_title, COUNT(a.application_id) AS applications,
       COUNT(DISTINCT a.candidate_id) AS distinct_applicants
FROM jobs j LEFT JOIN applications a ON j.job_id=a.job_id
GROUP BY j.job_title ORDER BY applications DESC;

-- 2: Funnel stage counts (one row per application)
SELECT COUNT(*) AS applications, COUNT(screening_date) AS screened,
       COUNT(interview_date) AS interviews, COUNT(offer_date) AS offers,
       COUNT(hire_date) AS hires
FROM applications;

-- 3: Source conversion and hiring volume
SELECT source, COUNT(*) AS applications, COUNT(hire_date) AS hires,
       ROUND(100.0*COUNT(hire_date)/NULLIF(COUNT(*),0),2) AS hire_rate_pct
FROM applications GROUP BY source ORDER BY hires DESC;

-- 4: Average number of calendar days from application to hire, completed hires only
SELECT ROUND(AVG(hire_date-application_date),2) AS average_days_to_hire
FROM applications WHERE hire_date IS NOT NULL;

-- 5: Accepted offers as a percentage of decided offers; exclude pending
SELECT SUM(CASE WHEN offer_status='Accepted' THEN 1 ELSE 0 END) AS accepted,
       SUM(CASE WHEN offer_status='Declined' THEN 1 ELSE 0 END) AS declined,
       ROUND(100.0*SUM(CASE WHEN offer_status='Accepted' THEN 1 ELSE 0 END) /
       NULLIF(SUM(CASE WHEN offer_status IN ('Accepted','Declined') THEN 1 ELSE 0 END),0),2)
       AS offer_acceptance_rate_pct
FROM applications;

-- 6: Compare AI screening-score distributions by final outcome.
-- Descriptive synthetic association only: not proof of screening accuracy or fairness.
SELECT final_status, COUNT(*) AS application_count,
       COUNT(screening_score) AS scored_count,
       ROUND(AVG(screening_score),2) AS mean_score
FROM applications GROUP BY final_status ORDER BY application_count DESC;

-- 7: Monthly hiring trends
SELECT TO_CHAR(application_date,'YYYY-MM') AS month, COUNT(*) AS applications,
       COUNT(hire_date) AS eventual_hires
FROM applications GROUP BY month ORDER BY month;
