import re,json,sys
def load(path):
    s=open(path,encoding='utf8').read()
    i=s.find('{'); 
    dec=json.JSONDecoder()
    obj,_=dec.raw_decode(s[i:])
    return obj
