"""Fetch the latest official NHS England monthly A&E CSV from the publication page."""
from datetime import date
from pathlib import Path
from urllib.parse import urljoin
import re
import requests
import pandas as pd
from bs4 import BeautifulSoup

ROOT=Path(__file__).resolve().parent
DATA=ROOT/"data"
DATA.mkdir(exist_ok=True)
today=date.today()
fy_start=today.year if today.month>=4 else today.year-1
fy=f"{fy_start}-{str(fy_start+1)[-2:]}"
root_url="https://www.england.nhs.uk/statistics/statistical-work-areas/ae-waiting-times-and-activity/"
headers={"User-Agent":"Mozilla/5.0 (compatible; data-analysis-project/1.0)"}
session=requests.Session()
root=session.get(root_url,headers=headers,timeout=45)
root.raise_for_status()
soup=BeautifulSoup(root.text,"html.parser")
year_page=None
for a in soup.find_all("a",href=True):
    label=" ".join(a.get_text(" ",strip=True).split())
    href=a["href"]
    if f"ae-attendances-and-emergency-admissions-{fy}" in href:
        year_page=urljoin(root_url,href)
        break
if not year_page:
    raise RuntimeError(f"Could not locate NHS publication page for financial year {fy} from {root_url}")
page=session.get(year_page,headers=headers,timeout=45)
page.raise_for_status()
soup=BeautifulSoup(page.text,"html.parser")
csv_link=None
csv_label=None
for a in soup.find_all("a",href=True):
    label=" ".join(a.get_text(" ",strip=True).split())
    href=urljoin(year_page,a["href"])
    if "monthly a&e" in label.lower() and ("csv" in label.lower() or href.lower().endswith(".csv")):
        csv_link=href
        csv_label=label
        break
if not csv_link:
    raise RuntimeError(f"No monthly A&E CSV link found on NHS publication page: {year_page}")
response=session.get(csv_link,headers=headers,timeout=90)
response.raise_for_status()
if len(response.content)<1000:
    raise RuntimeError("Downloaded NHS CSV is unexpectedly small; refusing to publish.")
target=DATA/"nhs_monthly_ae_latest.csv"
target.write_bytes(response.content)
# Validate that the response is a readable CSV, without assuming column names.
frame=pd.read_csv(target,encoding="utf-8-sig",low_memory=False)
if frame.empty or len(frame.columns)<2:
    raise RuntimeError("NHS CSV parsed but did not contain usable tabular data.")
(DATA/"SOURCE_METADATA.txt").write_text(
    "Source: NHS England A&E Attendances and Emergency Admissions\n"
    f"Publication page: {year_page}\n"
    f"CSV link label: {csv_label}\n"
    f"CSV URL: {csv_link}\n"
    f"Retrieved (UTC date): {today.isoformat()}\n"
    f"Rows: {len(frame)}\nColumns: {len(frame.columns)}\n"
    "This is operational aggregate data, not patient-level clinical records.\n",
    encoding="utf-8"
)
print(f"Downloaded {csv_label}")
print(f"Verified {len(frame):,} rows x {len(frame.columns)} columns")
print("Columns:", " | ".join(map(str,frame.columns)))
