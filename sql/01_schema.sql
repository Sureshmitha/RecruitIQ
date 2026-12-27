-- PostgreSQL: create a database named recruitiq in pgAdmin and run this script.
CREATE TABLE jobs (
    job_id varchar(8) PRIMARY KEY,
    job_title text NOT NULL,
    department text NOT NULL,
    open_positions integer NOT NULL CHECK (open_positions > 0)
);
CREATE TABLE applications (
    application_id varchar(12) PRIMARY KEY,
    candidate_id varchar(12) NOT NULL,
    job_id varchar(8) NOT NULL REFERENCES jobs(job_id),
    source text NOT NULL,
    application_date date NOT NULL,
    screening_score integer CHECK (screening_score BETWEEN 0 AND 100),
    screening_date date,
    interview_date date,
    offer_date date,
    offer_status text NOT NULL,
    hire_date date,
    final_status text NOT NULL
);
-- Import jobs.csv first, then applications_clean.csv using pgAdmin Import/Export Data:
-- CSV format, header Yes, delimiter comma; blank fields must become SQL NULL.
