import sys,json,pathlib
base=pathlib.Path(__file__).resolve().parent
def lookup(query):
 for file in ('airpods','ipad_pencil','watch_bands'):
  for item in json.loads((base/(file+'.json')).read_text()):
   if item['key']==query.lower().strip():return item
if __name__=='__main__':
 if len(sys.argv)!=2:raise SystemExit('Usage: python3 lookup_apple.py A2696')
 result=lookup(sys.argv[1])
 if not result:raise SystemExit('Unknown identifier')
 print(json.dumps(result,indent=2,ensure_ascii=False))
