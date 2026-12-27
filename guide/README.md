# RecruitIQ | Recruitment Funnel Analytics
A hands-on learning project for a fresher Data Analyst. All data are artificially generated and are **not** SphinxHire or real applicants' data.

## Business problem
A recruiting team wants to understand application volume, funnel drop-off, recruiting channels, days to hire, and offer acceptance. It also wants to describe how a simulated screening score varies by outcome. Do not treat that score as proof of actual screening quality, candidate merit, or fairness.

## Step 1 — Explore in Excel (start here)
1. Open `data/applications_raw.csv` in Excel. Save a copy as XLSX. Inspect the columns and find duplicate application IDs.
2. Open `data/jobs.csv` as a second sheet named **Jobs**. In your cleaned Applications sheet, add Job Title and Department with a lookup. Example if job_id is in C2: `=VLOOKUP(C2,Jobs!$A$2:$D$9,2,FALSE)` and use column 3 for Department. Use XLOOKUP if your Excel supports it.
3. Create a pivot table with Source as Rows, Application ID as Count in Values, and Final Status as Columns. Add a bar chart. Create a second pivot by Job Title. Write two observations.
4. Use `=IF(K2="","",K2-E2)` to calculate days to hire if columns have not been reordered; ensure dates are actual date cells. Check completed hires only. Formula references E=application_date and K=hire_date.

## Step 2 — Python data cleaning
Run from the extracted folder:
```powershell
python generate_data.py
python clean_data.py
```
No libraries need installation. Read both scripts and explain the cleaning logic, duplicate validation, source normalization and date integrity checks. Raw has intentional case/whitespace differences and duplicate records; preserve the source CSV. Cleaned data has 800 applications.

## Step 3 — PostgreSQL
Create a local database called recruitiq in pgAdmin. Open Query Tool, run sql/01_schema.sql, then import the two CSVs (jobs first). Enable Header and CSV format in pgAdmin; blank values should be SQL NULL for optional dates and scores. Verify 8 jobs and 800 apps. Before reading the answer queries, try to write the seven analyses yourself. The reference queries in sql/02_analytics.sql can be used to compare your own results.

## Step 4 — Power BI Desktop
Get Data → Text/CSV → jobs.csv and applications_clean.csv. Set date and number data types, relate Jobs[job_id] (one) to Applications[job_id] (many). Use the clean CSV, not the raw file. Add:
- KPI cards: applications, hires, average days to hire, offer acceptance
- Funnel: application → screened → interviewed → offered → hired
- Bar chart: hires and applications by recruiting source
- Line chart: application volumes by month
- Table: job title, applications, hires
- Slicers: source, job, application month
Use the DAX examples in guide/power_bi_measures.txt (change table names to match yours). Add a short written summary of what the dashboard shows. Save your own PBIX and take a screenshot for the portfolio.

## Step 5 — Explain and publish your work
Make a GitHub repo only after you can explain the data, SQL and metrics. Add your SQL and screenshot, describe the fictional source and limitations. Include the commands to reproduce your results. State that you used AI as a learning assistant if asked.

Once you have run the workflow and checked your own dashboard, use a resume bullet in your own words such as:
"Analyzed 800 synthetic recruitment applications using SQL and Python; built a dashboard tracking funnel conversion, sources, time to hire and offer acceptance." Only claim Power BI or Excel deliverables after actually building them.

## Definitions
- Applications: unique application IDs (not views, not real people).
- Interview / offer / hire: presence of the corresponding stage date.
- Offer acceptance: accepted / (accepted + declined); exclude pending.
- Time to hire: calendar days from application to hire; completed hires only.
- Source hire rate: hires / applications per source. A high rate with few applications may be unstable.
