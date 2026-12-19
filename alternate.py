import runpy
from client import *
assert Path(os.environ['FIXTURE_MANIFEST']).exists()
assert api('system/status')['appName'].lower()==APP
runpy.run_path('reference.py')
