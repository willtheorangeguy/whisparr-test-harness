from connect import Handler, events
from http.server import ThreadingHTTPServer
from client import *
import threading

def import_file(command, item, path, episode=None):
    with ThreadingHTTPServer(('',8090),Handler) as server:
        threading.Thread(target=server.serve_forever,daemon=True).start()
        config=next(x for x in api('notification/schema') if x['implementation']=='Webhook')
        config.update(name='Real import',onDownload=True)
        next(f for f in config['fields'] if f['name']=='url')['value']='http://runner:8090/event'
        notification=api('notification',config)
        try:
            candidate,=api('manualimport?folder=/data/staging')
            assert candidate['path']==str(path)
            file=dict(path=str(path),quality=candidate['quality'],languages=candidate['languages'])
            if episode:
                file.update(seriesId=item['id'],episodeIds=[episode['id']],seasonNumber=1)
            else:
                file.update(movieId=item['id'])

            command('ManualImport',files=[file],importMode='move')
            def deliveries():
                return [e for e in events if e['eventType']=='Download']
            event,=wait(deliveries)
            assert event['series' if episode else 'movie']['id']==item['id']
            if episode:
                assert event['episodes'][0]['id']==episode['id']
            (exchange/'event.json').write_text(json.dumps(dict(event='Download',fields=sorted(event))))
        finally:
            api('notification/'+str(notification['id']),method='DELETE')
