"""Generate deterministic fictional hiring data; no real candidate data."""
from datetime import date, timedelta
import csv, random
from pathlib import Path
R=random.Random(42)
D=Path(__file__).resolve().parent/'data'
D.mkdir(exist_ok=True)
jobs=[
    ('J01','Data Analyst','Data',4),('J02','Data Engineer','Data',3),
    ('J03','Software Engineer','Engineering',5),('J04','QA Engineer','Engineering',3),
    ('J05','AI Engineer','AI',3),('J06','Business Analyst','Product',2),
    ('J07','Cloud Engineer','Infrastructure',2),('J08','Product Analyst','Product',2)]
fields=['application_id','candidate_id','job_id','source','application_date','screening_score','screening_date','interview_date','offer_date','offer_status','hire_date','final_status']
def write(name, fields, rows):
    with (D/name).open('w',newline='',encoding='utf-8') as f:
        w=csv.writer(f);w.writerow(fields);w.writerows(rows)
write('jobs.csv',['job_id','job_title','department','open_positions'],jobs)
rows=[]
for i in range(1,801):
    job=R.choices(jobs,weights=[18,12,22,11,12,9,9,7])[0][0]
    source=R.choices(['LinkedIn','Career Website','Referral','Job Board','Campus'],weights=[30,24,15,23,8])[0]
    applied=date(2026,7,1)+timedelta(days=R.randrange(122))
    score=R.randrange(25,100)
    screening=applied+timedelta(days=R.randint(1,6))
    interview=offer=hire=''
    offer_status='Not Offered'
    if R.random()<0.07:
        screening='';score='';status='Application Pending'
    elif R.random()<(.23 + score/220):
        interview=screening+timedelta(days=R.randint(2,10))
        if R.random()<.42:
            offer=interview+timedelta(days=R.randint(1,7))
            luck=R.random()
            if luck<.69:
                offer_status='Accepted'; hire=offer+timedelta(days=R.randint(4,21));status='Hired'
            elif luck<.91:
                offer_status='Declined';status='Offer Declined'
            else:
                offer_status='Pending';status='Offer Pending'
        else:
            status='Rejected at Interview'
    else:
        status='Rejected at Screening'
    rows.append([f'A{i:04}',f'C{i:04}',job,source,applied,score,screening,interview,offer,offer_status,hire,status])
# deliberate raw data issues: whitespace/case and duplicated applications
raw=[row.copy() for row in rows]
for i in range(0,800,41):
    raw[i][3]=' '+raw[i][3].lower()+' '
raw.extend(row.copy() for row in raw[:12])
R.shuffle(raw)
write('applications_raw.csv',fields,raw)
print('Generated',len(raw),'raw rows and',len(jobs),'jobs')
