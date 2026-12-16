import json,re
d=json.load(open(__import__('sys').argv[1]));N=d['N']
for i,n in N.items(): n['id']=i
kids={}
for i,n in N.items(): kids.setdefault(n.get('p'),[]).append(i)
def anc(i):
    out=[];p=N[i].get('p')
    while p: out.append(N[p]);p=N[p].get('p')
    return out
R=lambda *a:a
RULES={
'type':[('Roll',r'roll'),('Spin',r'hand ?spin|palm ?spin|back spin|chest spin|body spin|extra (half )?spins|super ?spin|throws \(spins\)'),
 ('Pivot',r'pivot'),('Toss',r'throw|toss'),('Catch',r'catch'),('Wrap',r'\bwrap'),('Isolation',r'isolat'),
 ('Transition',r'transition'),('Turn',r'(?<!anti)turn|pirouette'),('Weave',r'weave'),('Rewind / trap',r'rewind|trap|\blocks?\b'),
 ('Stall / pendulum',r'stall|pendulum'),('Rocking',r'rocking'),('Bridge',r'bridge'),('Pass',r'hand pass'),('Stepping',r'stepping'),
 ('Sweep',r'sweep'),('Translation',r'translation'),('Float',r'\bfloat'),('Takeout / place-on',r'takeout|place-?on')],
'plane':[('Horizontal',r'horizontal'),('Vertical',r'vertical'),('Plane changing',r'plane chang'),('Circular',r'circular|vi ?-?chi')],
'hands':[('One hand',r'one[ -]arm|one[ -]hand|1-hand|1 arm|single hand'),('Two hands',r'\b2[ -](hand|arm)|two[ -](hand|arm)|both hands')],
'timing':[('Same time',r'same time'),('Split time',r'split[ -]time')],
'side':[('Left',r'\bleft\b'),('Right',r'\bright\b'),('Both sides',r'left and right|\bl/r\b|ambidextr')],
'palm':[('Palms up',r'palms? up'),('Palms down',r'palms? down')],
'body':[('Hands',r'\bhands?\b(?! pass)(?!ed)|palm|handspin'),('Wrists',r'wrist'),('Forearms',r'forearm'),('Elbows',r'elbow'),
 ('Upper arms',r'upper ?arm'),('Arms',r'\barm (pivot|position)'),('Shoulders',r'shoulder'),('Neck',r'\bneck'),('Throat',r'throat'),
 ('Chest',r'chest'),('Back',r'\bback (pivot|spin)'),('Head',r'\bhead\b|\bbrow\b'),('Whole body',r'\bbody\b')],
'contact':[('Single point',r'single point|one[ -]point|single contact'),('Caged',r'caged')],
'rot':[('Rolling away',r'roll(ing)? away|towards/away'),('Rolling towards',r'roll(ing)? towards|away/towards|to towards'),('Spinning forwards',r'spin(ning)? forwards|backwards/forwards|forwards/backwards|backwards to (towards/)?forwards'),
 ('Spinning backwards',r'spin(ning)? backwards|backwards/forwards|forwards/backwards|backwards to (towards/)?forwards'),('Clockwise',r'(?<!counter )clockwise'),('Counter-clockwise',r'counter ?clockwise'),
 ('Antispin',r'anti ?spin'),('Counter roll',r'counter roll'),('Extra spins',r'extra (half )?spins|super ?spin'),('Antiturn',r'antiturn'),
 ('Direction change',r'rewind|direction chang|backwards to forwards|forwards to (away|towards)| to (rolling |roll )?(away|towards)'),
 ('Back-to-front / front-to-back',r'btof|ftob|front/back')],
'tech':[('Chi roll',r'\bchi\b'),('T-roll',r'\bt-?rolls?\b|\bt roll|\bt-flip'),('Pressed',r'pressed'),('Pressure',r'pressure'),('Darkside',r'darkside'),
 ('Eccentric',r'eccentric'),('Inside chi',r'inside chi'),('Vi chi',r'vi ?-?chi'),('Box',r'\bbox\b'),('Fountain',r'fountain'),('Windmill',r'windmill'),
 ('Twistee',r'twistee'),('Corkscrew',r'corkscrew'),('Superman',r'superman'),('Steve / duckout',r'steve|duckout'),('Combover',r'combover'),
 ('Prayer',r'prayer'),('Palmspin / pirouette',r'palm ?spin|pirouette'),('Propeller',r'propell'),('Matrix',r'matrix'),('Caged',r'caged'),
 ('Continuous rolling',r'continuous'),('Halo',r'halo'),('Angel',r'angel'),('Conveyor',r'conveyor'),('Devils roll',r'devil'),('Wings',r'wings'),
 ('Helix',r'helix'),('Fishtail',r'fishtail'),('Head roll',r'head roll'),('Tracing',r'tracing'),('Tipping',r'tipping'),('Flip-flop',r'flip ?flop'),
 ('Confusatron',r'confusatron'),('Timing',r'timing'),('Extra beats',r'beats'),('Static',r'static')],
'role':[('Foundation',r'foundation|fundamental|introduction|\bintro\b|balance exercise|getting it rolling'),('Variation',r'variation'),
 ('Combination',r'combin|integrat'),('Transition / link',r'transition|direction chang|rewind'),('Entry / exit',r'entry|entrance|exit|takeout|place-?on')],
'other':[('Partner',r'partner')],
}
INHERIT={'plane','tech','role','type'}  # from skill / group / tree names in the Chi and Horizontal trees
THEORY={'n241','n238','n237','n257','n293'}
def match(text,dim):
    t=text.lower();return [v for v,rx in RULES[dim] if re.search(rx,t)]
out={}
for i,n in N.items():
    if n['k'] not in('move','extra'):continue
    SKIP={"Rolling Direction Change (bridge, drop, throw)","TwisTees – weaves, fountains, corkscrews","Hand TwisTees – weaves, fountains, corkscrews","Chi Rolls: pivots and bridges","Extra Half Spins (pivots or pressed)"}
    own=' | '.join([n['t']]+[x for x in n.get('aka',[]) if x not in SKIP])
    rot_own=' | '.join([n['t']]+n.get('aka',[]))
    a=anc(i);root=a[-1]['id'] if a else None
    ok=root in('n1','n149') and i not in THEORY
    planeTxt=' | '.join(x['t'] for x in a) if ok else ''
    sk=[x for x in a if x['k']=='skill']
    skTxt=sk[0]['t'] if ok and sk and not re.search(r',| and |&',sk[0]['t']) else ''
    tg={}
    for dim in RULES:
        v=match(rot_own if dim in('rot','role') else own,dim)
        iv=match(planeTxt,dim) if dim=='plane' and not v else match(skTxt,dim) if dim in('type','tech','role') else []
        v+=[x for x in iv if x not in v]
        if v: tg[dim]=v
    if i in THEORY: tg.setdefault('other',[]).append('Theory / goal')
    out[i]=tg

DUP=[('n52','n54','Same name apart from the "Vertical -" prefix'),
('n240','n4','Older-diagram note says it may be the same as the 1.0 One Sided Chi Rolls set'),
('n230','n161','Older-diagram note says it may be the same as 51.0 Combining Static Rolls'),
('n12','n34','Darkside Chi appears twice: left/right videos under 1.0 and away/towards videos under 4.0'),
('n13','n35','Darkside Chi appears twice: left/right videos under 1.0 and away/towards videos under 4.0'),
('n14','n34','Darkside Chi appears twice: left/right videos under 1.0 and away/towards videos under 4.0'),
('n15','n35','Darkside Chi appears twice: left/right videos under 1.0 and away/towards videos under 4.0'),
('n159','n165','Both are called "Minimal Steve" on the older diagram'),
('n164','n209','Both are called "One-Point of Contact static (airplane)" on the older diagram'),
('n171','n43','Both are called "Two handed rewinds" on the older diagram'),
('n171','n45','Both are called "Two handed rewinds" on the older diagram'),
('n218','n62','Both are two-handed traps and rewinds with plane changing, in different trees'),
('n174','n29','Hand pivots appear in both trees'),
('n178','n29','Elbow pivots appear in both trees'),
('n207','n169','Both are named Continuous Rolling'),
('n193','n198','Pirouette videos sit under 54.0 while 55.0 Pirouettes has none'),
]
dup={}
for a,b,r in DUP:
    dup.setdefault(a,[]).append([b,r]);dup.setdefault(b,[]).append([a,r])
EST={'n241','n237','n238'}|{i for i,n in N.items() if n['k']=='extra' and anc(i) and anc(i)[-1]['id']=='tVert'}
import os
od=__import__('sys').argv[2];os.makedirs(od,exist_ok=True)
files=[]
for i in sorted(set(out)|set(dup)):
    body={'tg':out.get(i,{})}
    if i in dup: body['dup']=dup[i]
    if i in EST: body['est']=1
    fp=f'{od}/{i}.json';json.dump(body,open(fp,'w'),ensure_ascii=False)
    files.append({'op':'update','path':'nodes/'+i,'file_path':fp,'ifVersion':d['V'][i]})
json.dump(files,open('files.json','w'))
print('files',len(files),'est',len(EST))
json.dump(out,open('tags.json','w'),indent=0)
for i,tg in out.items():
    print(N[i]['t'][:60].ljust(60),' ; '.join(f"{k}:{','.join(v)}" for k,v in tg.items()))
