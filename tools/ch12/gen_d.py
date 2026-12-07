"""Write use_figma scripts that rebuild a variant's frames from the captures: a render of each section/screen as the
background (filled later by upload_assets) and every text block as an editable text layer on top.

usage: python3 gen.py <Var> phone-screens <componentId> <frameIds comma list in order> <first> <last>
       python3 gen.py <Var> phone-chrome <phoneFrameId> <headerId> <progressId> <screensWrapId> <barId>
       python3 gen.py <Var> desktop <frameId> <first> <last> [append]
"""
import json, re, sys

LIB = r"""
const FAMS=__FAMS__;
const AV={};for(const f of await figma.listAvailableFontsAsync()){(AV[f.fontName.family]=AV[f.fontName.family]||[]).push(f.fontName.style);}
const WN={100:'Thin',200:'ExtraLight|Extra Light',300:'Light',400:'Regular',500:'Medium',600:'SemiBold|Semi Bold',700:'Bold',800:'ExtraBold|Extra Bold',900:'Black'};
const FC={};
function F(fi,w,it){const k=fi+'/'+w+'/'+it;if(FC[k])return FC[k];let fam=FAMS[fi];if(!AV[fam])fam='Inter';let best=null,bd=1e9;
 for(const st of AV[fam]){const isIt=/Italic/.test(st);const base=st.replace(/ ?Italic/,'')||'Regular';let wt=400;for(const n in WN)if(WN[n].split('|').includes(base))wt=+n;
  const d=Math.abs(wt-w)+(isIt!==!!it?1000:0);if(d<bd){bd=d;best=st;}}return FC[k]={family:fam,style:best};}
function P(h){const n=parseInt(h,16);return{type:'SOLID',color:{r:(n>>>24&255)/255,g:(n>>>16&255)/255,b:(n>>>8&255)/255},opacity:(n&255)/255};}
async function loadAll(list){const s=new Set();for(const b of list)for(const r of b[9]){const f=F(r[1],r[2],r[3]);s.add(f.family+'|'+f.style);}
 for(const k of s){const[family,style]=k.split('|');await figma.loadFontAsync({family,style});}}
function T(par,b){const[x,y,w,h,lines,lh,fh,al,rot,runs]=b;const t=figma.createText();const s=runs.map(r=>r[0]).join('');
 t.fontName=F(runs[0][1],runs[0][2],runs[0][3]);t.characters=s;let i=0;
 for(const r of runs){const n=r[0].length;if(!n)continue;t.setRangeFontName(i,i+n,F(r[1],r[2],r[3]));t.setRangeFontSize(i,i+n,Math.max(1,r[4]));
  t.setRangeFills(i,i+n,[P(r[6])]);t.setRangeLetterSpacing(i,i+n,{unit:'PIXELS',value:r[5]});i+=n;}
 t.lineHeight=lh?{unit:'PIXELS',value:lh}:{unit:'AUTO'};t.textAlignHorizontal=['LEFT','CENTER','RIGHT'][al];
 par.appendChild(t);t.name=s.replace(/\s+/g,' ').slice(0,48);
 if(lines<=1){t.textAutoResize='WIDTH_AND_HEIGHT';}else{t.resize(w+6,t.height);t.textAutoResize='HEIGHT';}
 const L=lh||fh*1.2;let tx=x,ty=y-(L-fh)/2;if(lines>1&&al===1)tx=x-3;if(lines>1&&al===2)tx=x-6;
 if(Math.abs(rot)>0.3){const a=-rot*Math.PI/180;t.rotation=-rot;const cx=x+w/2,cy=y+h/2,W=t.width,H=t.height;
  tx=cx-(W/2*Math.cos(a)+H/2*Math.sin(a));ty=cy-(-W/2*Math.sin(a)+H/2*Math.cos(a));}
 t.x=Math.round(tx*2)/2;t.y=Math.round(ty*2)/2;return t;}
function R(par,w,h,name){const r=figma.createRectangle();par.appendChild(r);r.resize(w,h);r.x=0;r.y=0;r.name=name;
 r.fills=[{type:'SOLID',color:{r:.85,g:.85,b:.85}}];r.locked=true;return r;}
function clear(f){for(const c of [...f.children])c.remove();}
function GRP(par,ts,name){if(!ts.length)return null;const g=figma.group(ts,par);g.name=name;return g;}
"""

FAMS = []


def col(c):
    m = re.findall(r'[\d.]+', c)
    r, g, b = (int(round(float(v))) for v in m[:3]); a = float(m[3]) if len(m) > 3 else 1.0
    if a == 0: return 'f5c54eff'   # gradient-clipped text (Var1's gold "2 feet"): its gradient is in the render's place, so use the gold
    return '%02x%02x%02x%02x' % (r, g, b, int(round(a * 255)))


def enc(blocks):
    out = []
    for b in blocks:
        runs = []
        for r in b['runs']:
            if r['fam'] not in FAMS: FAMS.append(r['fam'])
            runs.append([r['s'], FAMS.index(r['fam']), int(r['w']), 1 if r['it'] else 0, round(r['size'], 1), round(r['ls'], 2), col(r['col'])])
        al = {'LEFT': 0, 'CENTER': 1, 'RIGHT': 2}[b['align']]
        out.append([round(b['x'], 1), round(b['y'], 1), round(b['w'], 1), round(b['h'], 1), b['lines'], round(b['lh'], 1) if b['lh'] else 0,
                    round(b['firstH'], 1), al, round(b['rot'], 1), runs])
    return out


def emit(body, data):
    js = LIB.replace('__FAMS__', json.dumps(FAMS)) + 'const D=' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';\n' + body
    print(js)
    print(f'// {len(js)} chars', file=sys.stderr)


V, MODE = sys.argv[1], sys.argv[2]
OUT = f'/home/claude/shots/out/{V}'  # V passed as e.g. Var1-chapter-1

if MODE == 'phone-screens':
    comp, ids, a, z = sys.argv[3], sys.argv[4].split(','), int(sys.argv[5]), int(sys.argv[6])
    P = json.load(open(f'{OUT}/phone.json'))
    data = [[ids[i], f'{i + 1:02d} {P["screens"][i]["name"][:1].upper() + P["screens"][i]["name"][1:]}', enc(P['screens'][i]['blocks'])] for i in range(a - 1, z)]
    emit(f"""const comp=await figma.getNodeByIdAsync('{comp}');const TH={P['trackH']};const N={len(P['screens'])};const rects=[];
comp.resizeWithoutConstraints(N*390,TH);
for(const[id,name,bl]of D){{const f=await figma.getNodeByIdAsync(id);if(!f||f.type!=='FRAME')throw new Error('no frame '+id);
 await loadAll(bl);clear(f);f.resizeWithoutConstraints(390,TH);f.name=name;f.x=(parseInt(name)-1)*390;f.y=0;f.clipsContent=true;f.layoutMode='NONE';
 const r=R(f,390,TH,'Render — art, photos, boxes, highlights (text hidden)');rects.push(r.id);
 GRP(f,bl.map(b=>T(f,b)),'Text');}}
return{{rects}};""", data)

elif MODE == 'phone-chrome':
    pf, hid, pid, sid, bid = sys.argv[3:8]
    P = json.load(open(f'{OUT}/phone.json')); s0 = P['screens'][0]
    TY, TH = P['trackY'], P['trackH']
    data = [enc(s0['top']), enc(s0['bot'])]
    emit(f"""const TY={TY},TH={TH};const rects=[];
const ph=await figma.getNodeByIdAsync('{pf}');const hd=await figma.getNodeByIdAsync('{hid}');const pr=await figma.getNodeByIdAsync('{pid}');
const sc=await figma.getNodeByIdAsync('{sid}');const bar=await figma.getNodeByIdAsync('{bid}');
await loadAll(D[0]);await loadAll(D[1]);
clear(hd);hd.resizeWithoutConstraints(390,TY);hd.y=0;hd.layoutMode='NONE';rects.push(R(hd,390,TY,'Render — header and progress (text hidden)').id);GRP(hd,D[0].map(b=>T(hd,b)),'Text');hd.name='Header + reading progress';
if(pr)pr.remove();
sc.y=TY;sc.resizeWithoutConstraints(390,TH);
clear(bar);bar.resizeWithoutConstraints(390,844-TY-TH);bar.y=TY+TH;bar.layoutMode='NONE';rects.push(R(bar,390,844-TY-TH,'Render — bottom bar (text hidden)').id);GRP(bar,D[1].map(b=>T(bar,b)),'Text');
return{{rects}};""", data)

elif MODE == 'desktop':
    fid, a, z = sys.argv[3], int(sys.argv[4]), int(sys.argv[5])
    KEEP = sys.argv[6] if len(sys.argv) > 6 else ''   # id of a section frame to keep at the top (a Figma-only hero)
    OFF = float(sys.argv[7]) if len(sys.argv) > 7 else 0
    D = json.load(open(f'{OUT}/desktop.json'))
    secs = D['sections']
    if V == 'Var1-story-only':   # the scroll story replaces the two tall scroll-track bands
        st = json.load(open(f'{OUT}/story.json'))
        names = {0: 'Hero — scroll story 1 of 4 (opening)', 2: 'Scroll story 2 of 4 — 1875', 3: 'Scroll story 3 of 4 — 1990s', 6: 'Scroll story 4 of 4 — 1993'}
        story = [{'name': names[i], 'h': 900, 'img': st[i]['img'], 'blocks': st[i]['blocks']} for i in (0, 2, 3, 6)]
        secs = story + [s for s in secs if s['cls'] not in ('scrollElement', 'spacer')]
    y = OFF; rows = []
    import os
    NM = json.load(open(f'{OUT}/names.json')) if os.path.exists(f'{OUT}/names.json') else []
    for i, s in enumerate(secs):
        name = (NM[i] if i < len(NM) else None) or s.get('name') or (s['head'][:40] or s['cls'] or s['tag'])
        rows.append([i, name, y, s['h'], s['img'], enc(s['blocks'])]); y += s['h']
    json.dump([[r[0], r[1], r[2], r[3], r[4]] for r in rows], open(f'{OUT}/desktop-plan.json', 'w'))
    data = [[r[0], r[1], r[2], r[3], r[5]] for r in rows[a:z + 1]]
    emit(f"""const fr=await figma.getNodeByIdAsync('{fid}');if(!fr||fr.type!=='FRAME')throw new Error('no frame');const rects=[],frames=[];
{('for(const c of [...fr.children])if(c.id!==\'' + KEEP + '\')c.remove();') if (a == 0 and KEEP) else ('clear(fr);' if a == 0 else '')}fr.layoutMode='NONE';fr.resizeWithoutConstraints(1440,{y});fr.clipsContent=true;fr.fills=[];
for(const[i,name,y,h,bl]of D){{await loadAll(bl);const f=figma.createFrame();fr.appendChild(f);f.name=name;f.resizeWithoutConstraints(1440,h);f.x=0;f.y=y;f.clipsContent=true;f.fills=[];
 rects.push(R(f,1440,h,'Render — art, photos, boxes, highlights (text hidden)').id);frames.push(f.id);GRP(f,bl.map(b=>T(f,b)),'Text');}}
return{{rects,frames}};""", data)
