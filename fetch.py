"""Optional upstream reproduction. Reads JSON only, never installs npm packages."""
from pathlib import Path
import base64, hashlib, io, json, tarfile, urllib.request,sys

def fetch(out):
    out.mkdir(exist_ok=True,parents=True)
    for v,m in json.loads(Path(__file__).with_name('inputs.json').read_text()).items():
        assert m['license']=='CC0-1.0'
        assert m['url']=='https://registry.npmjs.org/@mdn/browser-compat-data/-/browser-compat-data-'+v+'.tgz'
        data=urllib.request.urlopen(m['url'],timeout=60).read()
        if 'sha512-'+base64.b64encode(hashlib.sha512(data).digest()).decode()!=m['integrity']:
            raise ValueError(v)
        with tarfile.open(fileobj=io.BytesIO(data),mode='r:gz') as f:
            for name in ['LICENSE','data.json']:
                blob=f.extractfile('package/'+name).read()
                (out/(v+'-'+name)).write_bytes(blob)
                print(v,name,len(blob),hashlib.sha256(blob).hexdigest())
if __name__=='__main__': fetch(Path(sys.argv[1]))
