"""Clean and validate raw data with Python's standard library."""
import csv
from datetime import date
from pathlib import Path
D=Path(__file__).resolve().parent/'data'
valid_sources={s.lower():s for s in ['LinkedIn','Career Website','Referral','Job Board','Campus']}
date_cols=['application_date','screening_date','interview_date','offer_date','hire_date']
def load(path):
    with path.open(encoding='utf-8-sig',newline='') as f:
        return list(csv.DictReader(f))
def clean():
    raw=load(D/'applications_raw.csv')
    jobs={r['job_id'] for r in load(D/'jobs.csv')}
    out={}
    for row in raw:
        row={k:(v or '').strip() for k,v in row.items()}
        row['source']=valid_sources[row['source'].lower()]
        assert row['job_id'] in jobs, 'Unknown job'
        assert row['candidate_id'] and row['application_id']
        score=row['screening_score']
        if score: assert 0<=int(score)<=100
        dates=[date.fromisoformat(row[k]) for k in date_cols if row[k]]
        assert dates==sorted(dates), 'Date order invalid'
        assert (row['final_status']=='Hired') == bool(row['hire_date'])
        assert (row['offer_status']=='Accepted') == bool(row['hire_date'])
        if row['offer_date']: assert row['interview_date']
        if row['interview_date']: assert row['screening_date']
        if row['application_id'] in out:
            assert out[row['application_id']]==row, 'Conflicting duplicate'
        out[row['application_id']]=row
    cleaned=[out[k] for k in sorted(out)]
    with (D/'applications_clean.csv').open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=list(raw[0])); w.writeheader();w.writerows(cleaned)
    print(f'{len(raw)} raw rows → {len(cleaned)} unique applications; removed {len(raw)-len(cleaned)} duplicate rows.')
    return cleaned
if __name__=='__main__': clean()
