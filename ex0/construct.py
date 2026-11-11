import os
'''import sys


if hasattr(sys, 'real_prefix') or (hasattr(sys, 'base_prefix') and
                                   sys.base_prefix != sys.prefix):
    print("Inside venv")
else:
    print("Not in venv")'''

if 'VIRTUAL_ENV' in os.environ:
    print("inside venv")
else:
    print("Not in venv")
