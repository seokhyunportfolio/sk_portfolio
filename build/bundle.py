import json,gzip,base64,glob,os,sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
only=sys.argv[1:]
files=only or (glob.glob('*.html')+glob.glob('projects/*.html')+['css/style.css','js/main.js'])
d={f:open(f).read() for f in files}
b=base64.b64encode(gzip.compress(json.dumps(d).encode(),9)).decode()
open('/tmp/bundle.b64','w').write(b); print(len(b))
