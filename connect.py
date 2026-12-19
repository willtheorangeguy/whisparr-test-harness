from client import *
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import threading

events=[]
class Handler(BaseHTTPRequestHandler):
    def do_POST(self):
        payload=json.loads(self.rfile.read(int(self.headers['Content-Length'])))
        events.append(payload)
        self.send_response(200)
        self.end_headers()

if __name__=='__main__':
    with ThreadingHTTPServer(('',8090), Handler) as server:
        threading.Thread(target=server.serve_forever,daemon=True).start()
        config=next(x for x in api('notification/schema') if x['implementation']=='Webhook')
        config['name']='Fixture receiver'
        config['onReleaseImport' if APP in ('readarr','lidarr') else 'onDownload']=True
        for field in config['fields']:
            if field['name']=='url':
                field['value']='http://runner:8090/event'
        api('notification/test',config)
        wait(lambda:events)
        assert events[0]['eventType']=='Test'
        print(json.dumps(dict(event='Test',fields=sorted(events[0]))))
