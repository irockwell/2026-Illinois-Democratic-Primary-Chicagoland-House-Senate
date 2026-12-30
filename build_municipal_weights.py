"""Generate the primary map's municipal population shares from Illinois 2020 blocks."""
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

import shapefile
from shapely import STRtree, points
from shapely.geometry import shape
from shapely.ops import unary_union

def features(name):
    return json.loads(Path(name+'.json').read_text())['features']

def load_blocks(path):
    if path.suffix == '.json':
        return json.loads(path.read_text())
    records = shapefile.Reader(str(path)).iterRecords(fields=['INTPTLAT20','INTPTLON20','POP20'])
    return [(float(x),float(y),int(pop)) for y,x,pop in records if pop]

def canonical(name):
    return {'Saint Charles':'St Charles','Mchenry':'McHenry','Mccullom Lake':'McCullom Lake'}.get(name,name)

def main():
    blocks=load_blocks(Path(sys.argv[1]))
    pts=points([b[:2] for b in blocks])
    tree=STRtree(pts)
    results={}
    for county in ['cook','dupage','lake','kane','will','mchenry']:
        prefix='' if county=='cook' else county+'_'
        towns={}
        for f in features(prefix+'municipalities'):
            name=canonical(f['properties']['name'])
            if name=='Chicago':continue
            for j in tree.query(shape(f['geometry']).buffer(0),predicate='contains'):
                towns[j]=name
        def weights(g):
            counts=Counter()
            for j in tree.query(g,predicate='contains'):
                counts[towns.get(j)]+=blocks[j][2]
            total=sum(counts.values())
            return {k:round(v/total,10) for k,v in counts.items() if k}
        groups=defaultdict(list)
        for f in features(prefix+'election_data'):
            p=f['properties']
            base=re.sub(r'_CD\d+$','',p['name'])
            groups[base].append((p,shape(f['geometry']).buffer(0)))
        table={}
        for name,parts in groups.items():
            # Senate returns apply to the entire reporting unit, even when drawn in parts.
            whole=unary_union([g for p,g in parts])
            shares=weights(whole)
            table[name]=shares
            for p,g in parts:
                if p['name']!=name:
                    table[p['name']]=weights(g)
        results[county]=table
        print(county,len(groups),sum(len(table[k])>1 for k in groups),sum(not table[k] for k in groups))
    Path(sys.argv[2] if len(sys.argv)>2 else 'municipal_weights.json').write_text(json.dumps(results,sort_keys=True,separators=(',',':'))+'\n')

if __name__=='__main__':
    main()
