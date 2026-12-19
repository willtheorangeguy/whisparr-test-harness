import json, os, subprocess, sys, uuid, re
from pathlib import Path
from settings import APP

action = sys.argv[1]
state = Path('.state')
env = os.environ
project = env.get('PROJECT_NAME') or (
    state.read_text() if action != 'test' and state.exists()
    else APP + '-' + uuid.uuid4().hex[:12])
if not re.fullmatch(APP + '-[a-z0-9-]+', project):
    raise ValueError('Use an app-prefixed project name')
if action in ('up','seed'):
    state.write_text(project)
print('Project', project, flush=True)
template = 'compose.yaml' if Path('compose.yaml').exists() else 'docker-compose.yml'
base = ['docker','compose','-p',project,'-f',template]
if env.get('EXTENSION_OVERRIDE'):
    base += ['-f',env['EXTENSION_OVERRIDE']]

def run(*args, capture=False, check=True):
    return subprocess.run(base + list(args), check=check, text=True, encoding="utf8", errors="replace",
                          stdout=subprocess.PIPE if capture else None).stdout

def logs():
    lines = run('logs','--no-color','--tail','150','app',capture=True,check=False)
    return '\n'.join(re.sub(r'[a-fA-F0-9]{32,}', '[redacted]', line)
                     for line in lines.splitlines()
                     if not re.search('key|token|password|auth|cookie|secret|https?://',line,re.I))

def inside(*args):
    return run('exec','-T','runner','python','probe.py',*args,capture=True)

if action in ('down','reset'):
    run('down', *(['-v','--rmi','local'] if action=='reset' else []))
    if action=='reset' and state.exists() and state.read_text()==project:
        state.unlink()
elif action=='logs':
    print(logs())
elif action in ('test','up','seed'):
    out = Path('artifacts') / project
    out.mkdir(parents=True,exist_ok=True)
    result = dict(project=project, action=action, passed=False)
    owned=False
    try:
        config=json.loads(run('config','--format','json',capture=True))
        result['image']=config['services']['app']['image']
        assert all(n.get('internal') for n in config['networks'].values())
        for svc in config['services'].values():
            assert not any(svc.get(k) for k in ('privileged','network_mode','ports','devices','cap_add'))
            assert all(m['type']=='volume' for m in svc.get('volumes',[]))
        if action=='test' and run('ps','-aq',capture=True).strip():
            raise SystemExit('Project already in use')
        for volume in config['volumes'].values():
            assert not volume.get('external') and not volume.get('driver_opts')
            assert volume['name'].startswith(project+'_')
        image=result['image']
        volume=project+'_config'
        existing=subprocess.run(['docker','volume','inspect',volume],capture_output=True)
        if existing.returncode==0:
            if action=='test':
                raise SystemExit('Use a fresh project name')
            previous=out/'image'
            if not previous.exists() or previous.read_text()!=image:
                raise SystemExit('Image changed. Use a fresh project or reset first.')
        (out/'image').write_text(image)
        owned=True
        builds = [service for service in ('runner', 'extension')
                  if config['services'].get(service, {}).get('build')]
        if builds:
            run('build', *builds, capture=True)
        run('up','-d','runner','app')
        route=run('exec','-T','runner','cat','/proc/net/route',capture=True)
        assert not any(row.split()[1]=='00000000' for row in route.splitlines()[1:])
        result['runtime'] = json.loads(inside('ready'))
        print(result['runtime'])
        result['connect']=json.loads(run('exec','-T','runner','python','connect.py',capture=True))
        if action!='up':
            run('stop','app')
            run('exec','-T','runner','python','catalog.py')
            run('start','app')
            inside('ready')
            if env.get('CONNECT_IMPORT')=='1':
                inside('seed','import')
                result['delivery']=json.loads(run('exec','-T','runner','cat','/exchange/event.json',capture=True))
            else:
                inside('seed')
            before=run('exec','-T','runner','cat','/exchange/fixture.json',capture=True)
            inside('seed')
            assert before==run('exec','-T','runner','cat','/exchange/fixture.json',capture=True)
            result['fixture']=json.loads(before)
        if action=='test':
            inside('negative')
            result['negative_control']='effect absent'
            def invoke(hook):
                file=Path(env[hook]).resolve(strict=True)
                run('run','--rm','--no-deps','-v',str(file)+':/suite/custom.py:ro',
                    'extension','python','custom.py')
            if env.get('EXTENSION_RUNNER'):
                invoke('EXTENSION_RUNNER')
            else:
                run('run','--rm','--no-deps','extension')
            if env.get('ASSERTION_HOOK'):
                invoke('ASSERTION_HOOK')
            else:
                inside('assert')
        result['passed']=True
    finally:
        (out/'result.json').write_text(json.dumps(result,indent=2))
        from xml.etree import ElementTree as ET
        suite=ET.Element('testsuite',name=APP,tests='1',failures=str(int(not result['passed'])))
        case=ET.SubElement(suite,'testcase',name=action)
        if not result['passed']:
            ET.SubElement(case,'failure',message='See sanitized Docker log and runner output')
        ET.ElementTree(suite).write(out/'junit.xml')
        if owned and action=='test':
            try:
                (out/'docker.log').write_text(logs(),encoding='utf8')
            finally:
                if result['passed'] or env.get('KEEP_ON_FAILURE')!='1':
                    run('down','-v','--rmi','local')
else:
    raise SystemExit('Expected up, seed, test, logs, down or reset')
