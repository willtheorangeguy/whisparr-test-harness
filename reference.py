from client import *
d=json.loads(manifest.read_text())
scene,=[m for m in api('movie') if m['itemType']=='scene' and m['id']==d['id']]
file=api('moviefile/'+str(scene['movieFileId']))
(exchange/'inventory.json').write_text(json.dumps(dict(id=scene['id'],type=scene['itemType'],basename=Path(file['path']).name)))
