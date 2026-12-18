"""Reproduce the US HCV screen and aggregate checks with Python 3 (standard library).
Run python3 check.py [path/to/retraction_watch.csv]. Writes CSVs in the current
directory. Network sources change. The report gives the snapshot date and counts.
The arithmetic below transcribes published counts, not individual records.
"""
from collections import Counter
import csv
from datetime import date, datetime
import hashlib
import io
import json
from pathlib import Path
import re
import sys
from urllib.parse import urlencode
from urllib.request import urlopen
import xml.etree.ElementTree as ET

FIRST, LAST = date(1986,12,18), date(2026,12,18)
TERMS = re.compile(r'\bhepatitis[ ‐‑–-]+c\b|\bhcv\b|\balbinterferon\b|\balbuferon\b',re.I)
SOURCE = 'https://gitlab.com/crossref/retraction-watch-data/-/raw/main/retraction_watch.csv'
QUERY = ('SRC:MED AND AUTH:"Benhamou Y" AND (TITLE_ABS:albinterferon OR '
         'TITLE_ABS:albuferon OR TITLE_ABS:"alb-IFN" OR TITLE_ABS:"albumin interferon") '
         f'AND FIRST_PDATE:[{FIRST} TO {LAST}]')

def download(url):
    with urlopen(url, timeout=90) as response:
        return response.read()

def write(name, fields, rows):
    with open(name,'w',encoding='utf-8-sig',newline='') as out:
        writer = csv.DictWriter(out, fieldnames=fields, extrasaction='ignore')
        writer.writeheader()
        writer.writerows(rows)

def parsed(value):
    return datetime.strptime(value.split()[0],'%m/%d/%Y').date()

def screen(data):
    rows = csv.DictReader(io.StringIO(data.decode('utf-8-sig')))
    found, total, last = [], 0, date.min
    for row in rows:
        total += 1
        if row['RetractionDate']:
            last = max(last,parsed(row['RetractionDate']))
        if 'United States' not in row['Country'].split(';') or not TERMS.search(row['Title']):
            continue
        if not (FIRST <= parsed(row['OriginalPaperDate']) <= LAST and parsed(row['RetractionDate']) <= LAST):
            continue
        for field in ['OriginalPaperDate','RetractionDate']:
            row[field] = parsed(row[field]).isoformat()
        doi = row['RetractionDOI']
        row['NoticeLink'] = 'https://doi.org/'+doi if doi.startswith('10.') else ''
        found.append(row)
    print('Crossref / Retraction Watch',hashlib.sha256(data).hexdigest(),total,'rows, latest notice',last)
    print(len(found),'notices for',len({x['Title'] for x in found}),'titles',Counter(x['RetractionNature'] for x in found))
    print('Retractions with the author string Waris',sum('Waris' in x['Author'] and x['RetractionNature']=='Retraction' for x in found))
    write('us-notices.csv', ['Record ID','OriginalPaperDate','Title','Journal','Author','Country','OriginalPaperDOI',
          'OriginalPaperPubMedID','RetractionNature','RetractionDate','NoticeLink','RetractionPubMedID','Reason'],found)

def papers():
    params = dict(query=QUERY,format='json',resultType='core',pageSize=100)
    data = json.loads(download('https://www.ebi.ac.uk/europepmc/webservices/rest/search?'+urlencode(params)))
    articles = data['resultList']['result']
    assert len(articles)==data['hitCount']
    for row in articles:
        row['link']='https://pubmed.ncbi.nlm.nih.gov/'+row['id']+'/'
        row['listed_in_author_string']='Benhamou Y' in row['authorString']
    write('albuferon-papers.csv',['id','firstPublicationDate','title','link','doi','pmcid','listed_in_author_string','authorString'],articles)
    print(len(articles),'MED records. Search can also match study group members.')
    for pmc in ['PMC3175757','PMC3766841']:
        text = download(f'https://pmc-oa-opendata.s3.amazonaws.com/{pmc}.1/{pmc}.1.xml')
        root = ET.fromstring(text)
        paras = [''.join(p.itertext()) for p in root.iter('p')]
        print(pmc,'author statements present',any('Yves Benhamou is a consultant' in p or 'YB has received' in p for p in paras))
        print('Financial terms in article text',re.findall(r'frontpoint|hedge fund|skowron|expert network',' '.join(paras),re.I))

def trials():
    for key,n,week in [('NCT00402428',1331,72),('NCT00411385',933,48)]:
        record=json.loads(download('https://clinicaltrials.gov/api/v2/studies/'+key))
        protocol=record['protocolSection']
        outcome=protocol['outcomesModule']['primaryOutcomes'][0]
        print(key,protocol['designModule']['enrollmentInfo'],outcome,record['hasResults'])
        assert protocol['designModule']['enrollmentInfo']['count']==n
        assert 'sustained virologic response' in outcome['measure'].lower()
        assert outcome['timeFrame'].lower()==f'week {week}'
    # Zeuzem PMID 20600013 abstract and Nelson PMC3175757 Table 2
    counts = [[(225,441,51.0),(213,442,48.2),(208,440,47.3)],
              [(263,310,84.8),(249,312,79.8),(248,310,80.0)]]
    denominators=[]
    for study in counts:
        for num,den,rate in study:
            assert round(100*num/den,1)==rate
        denominators.append(sum(den for _,den,_ in study))
    print('SVR denominators',denominators,'combined',sum(denominators))
    # Nelson, safety analysis as treated. Thompson PMC3766841 Methods and Results.
    assert sum([309,313,310])==denominators[1]
    assert round(100*118/310,1)==38.1
    cohort=[denominators[0]-683-99-44,denominators[1]-302-52-37]
    assert cohort==[497,541] and sum(cohort)==1038
    print('Analysis groups after exclusions',cohort,'combined',sum(cohort))

if __name__=='__main__':
    screen(Path(sys.argv[1]).read_bytes() if len(sys.argv)>1 else download(SOURCE))
    papers()
    trials()
