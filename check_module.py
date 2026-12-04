import rebuild_all
import sys

print("Python executable:", sys.executable)
print("Module file:", rebuild_all.__file__)
print("Module path:", rebuild_all.__path__ if hasattr(rebuild_all, '__path__') else 'N/A')

# Check all paths where rebuild_all might be loaded from
import os
for p in sys.path:
    candidate = os.path.join(p, 'rebuild_all.py')
    if os.path.exists(candidate):
        print(f"Found source at: {candidate}")
    candidate_pyc = os.path.join(p, 'rebuild_all.pyc')
    if os.path.exists(candidate_pyc):
        print(f"Found .pyc at: {candidate_pyc}")