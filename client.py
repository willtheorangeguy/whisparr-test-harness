import json, time, os
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import HTTPError
from settings import APP, API, PORT, VERSION

exchange = Path('/exchange')
manifest = exchange/'fixture.json'
key = exchange/'key'
url = f'http://app:{PORT}/api/{API}/'

def api(path, body=None, method=None, token=None):
    req = Request(url + path, json.dumps(body).encode() if body is not None else None,
                  {'X-Api-Key': token or key.read_text(), 'Content-Type':'application/json'}, method=method)
    with urlopen(req, timeout=10) as response:
        return json.loads(response.read() or 'null')

def wait(fn):
    end = time.monotonic()+120
    while time.monotonic()<end:
        value = fn()
        if value:
            return value
        time.sleep(1)
    raise TimeoutError(fn.__name__)
