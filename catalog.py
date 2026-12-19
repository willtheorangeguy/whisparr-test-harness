from client import *
import sqlite3

db = sqlite3.connect('/config/'+APP+('3' if APP=='whisparr' else '')+'.db')
def add(table, **row):
    sql = f"INSERT INTO {table} ({','.join(row)}) VALUES ({','.join('?' for _ in row)})"
    return db.execute(sql,list(row.values())).lastrowid

profile = int((exchange/'profile').read_text())
title = 'Quartz Meadow'
folder = '/data/library/'+title
now = '2024-01-01 00:00:00'
if not db.execute('SELECT 1 FROM Movies').fetchone():
    uid = '11111111-2222-4333-8444-555555555555'
    mid = add('MovieMetadata',ForeignId=uid,MetadataSource=1,StashId=uid,Images='[]',Genres='[]',
              Title=title,SortTitle='quartz meadow',CleanTitle='quartzmeadow',OriginalLanguage=1,
              Status=1,Runtime=1,Year=2024,ReleaseDate='2024-01-01',ReleaseDateUtc=now,
              Ratings='{}',Recommendations='[]',ItemType=1,PerformerNames='[]',PerformerForeignIds='[]')
    add('Movies',Path=folder,Monitored=1,QualityProfileId=profile,Added=now,Tags='[]',MovieMetadataId=mid)
db.commit()
