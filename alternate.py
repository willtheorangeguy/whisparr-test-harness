import runpy
from client import *
assert api('system/status')['appName'].lower()==APP
runpy.run_path('reference.py')
