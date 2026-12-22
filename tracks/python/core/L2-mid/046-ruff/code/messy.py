# module: messy on purpose
import os, sys
import json
from typing import List, Optional

def load( path, seen = [] ):
    seen.append(path)
    try:
        f = open(path)
        return json.load(f)
    except:
        return None

def find(items:List[str], name:Optional[str]=None):
    for item in items:
        if item == name:
            return True
    return False

def report(total):
    unused = 5
    print(f"done")
    if total == None: return
    print('total: ' + str(total))
