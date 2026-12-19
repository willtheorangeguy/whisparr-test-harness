from client import *
import sys, subprocess, xml.etree.ElementTree as ET
from urllib.error import URLError

def ready():
    try:
        token = ET.parse('/config/config.xml').findtext('ApiKey')
        if not token:
            return
        key.write_text(token)
        return api('system/status')
    except (OSError,ET.ParseError,URLError):
        return

def bootstrap():
    status = wait(ready)
    print(json.dumps({'version':status['version'],'name':status['appName'],'arch':os.uname().machine}))
    assert status['version']==VERSION, status['version']
    try:
        api('system/status',token='bad')
    except HTTPError as exc:
        assert exc.code in (401,403)
    else:
        raise AssertionError('invalid key accepted')
    for folder in ('library','staging'):
        path = Path('/data')/folder
        path.mkdir(exist_ok=True)
        os.chown(path,1000,1000)
    if not any(r['path']=='/data/library' for r in api('rootfolder')):
        api('rootfolder',{'path':'/data/library'})

def media(path):
    path.parent.mkdir(parents=True,exist_ok=True)
    if not path.exists():
        subprocess.run(['ffmpeg','-loglevel','error','-f','lavfi','-i','testsrc2=size=1280x720:rate=24','-f','lavfi','-i','sine=frequency=440','-c:a','aac','-t','8','-c:v','libx264','-preset','ultrafast',str(path)],check=True)
    assert float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',str(path)]))>=7

def command(name, **params):
    job = api('command',dict(name=name,**params))
    def done():
        state = api('command/'+str(job['id']))['status']
        assert state not in ('failed','aborted'),state
        return state=='completed'
    wait(done)

def seed():
    item,=api('movie')
    assert item['itemType']=='scene' and item['title']=='Quartz Meadow'
    path=Path(item['path'])/'Quartz Meadow (2024) HDTV-720p.mkv'
    if len(sys.argv)>2 and not (exchange/'event.json').exists():
        from delivery import import_file
        source=Path('/data/staging')/path.name
        media(source)
        import_file(command,item,source)
    elif not (exchange/'event.json').exists():
        media(path)
    command('RescanMovie',movieId=item['id'])
    item,=api('movie')
    assert item['hasFile']
    f=api('moviefile/'+str(item['movieFileId']))
    assert Path(f['path']).is_file()
    return dict(id=item['id'],type='scene',basename=Path(f['path']).name)

def effect(d):
    output=exchange/'inventory.json'
    if not output.exists():
        return False
    assert json.loads(output.read_text())==d
    return True
action=sys.argv[1]
if action=='ready':
    bootstrap()
    (exchange/'profile').write_text(str(api('qualityprofile')[0]['id']))
elif action=='seed':
    data = seed()
    manifest.write_text(json.dumps(data))
else:
    data=json.loads(manifest.read_text())
    assert effect(data)==(action=='assert'), 'unexpected extension effect'


