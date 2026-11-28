import re, shutil, sys, os, json
from PIL import Image
spec=json.loads(sys.argv[1]); src=sys.argv[2]; d=src+'/word/'
x=open(d+'document.xml').read(); rels=open(d+'_rels/document.xml.rels').read()
rid={}
for m in re.finditer(r'<Relationship [^>]*/>',rels):
    a=dict(re.findall(r'(\w+)="([^"]*)"',m.group(0))); rid[a['Target']]=a['Id']
maxr=max(int(r[3:]) for r in re.findall(r'Id="(rId\d+)"',rels))
maxdoc=max(int(i) for i in re.findall(r'<wp:docPr id="(\d+)"',x))
new=[]
for target,parts in spec.items():
    r=rid['media/'+target]
    paras=re.findall(r'<w:p[ >](?:(?!</w:p>).)*?</w:p>',x,flags=re.S)
    para=[p for p in paras if f'r:embed="{r}"' in p]; assert len(para)==1, target; para=para[0]
    cx=int(re.search(r'<wp:extent cx="(\d+)"',para).group(1)); out=[]
    for i,f in enumerate(parts):
        maxr+=1; maxdoc+=1; nr=f'rId{maxr}'; name=f'split_{target[:-4]}_{i}.png'
        shutil.copy(f, d+'media/'+name)
        new.append(f'<Relationship Id="{nr}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="media/{name}"/>')
        w,h=Image.open(f).size; cy=int(cx*h/w)
        q=para.replace(f'r:embed="{r}"',f'r:embed="{nr}"')
        q=re.sub(r'(<wp:extent cx="\d+" cy=")\d+(")',lambda m:m.group(1)+str(cy)+m.group(2),q)
        q=re.sub(r'(<a:ext cx="\d+" cy=")\d+(")',lambda m:m.group(1)+str(cy)+m.group(2),q)
        q=re.sub(r'<wp:docPr id="\d+"',f'<wp:docPr id="{maxdoc}"',q)
        q=re.sub(r'(<pic:cNvPr id=")\d+(")',lambda m:m.group(1)+str(maxdoc)+m.group(2),q)
        out.append(q)
    x=x.replace(para,''.join(out),1)
    rels=re.sub(r'<Relationship Id="%s"[^>]*/>'%r,'',rels); os.remove(d+'media/'+target)
open(d+'document.xml','w').write(x)
open(d+'_rels/document.xml.rels','w').write(rels.replace('</Relationships>',''.join(new)+'</Relationships>'))
