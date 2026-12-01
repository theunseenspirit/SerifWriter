import re, sys
ms_path, all_path, out_path, sec_out = sys.argv[1:5]
ref = {1:'Mark 14:16',2:'Acts 1:18',3:'Matthew 9:18',4:'Mark 15:25',5:'1 Samuel 17:4',6:'Genesis 1:21',7:'1 Samuel 28:6',8:'2 Kings 8:26',9:'Mark 6:8',10:'Matthew 8:5',
11:'Acts 9:7',12:'2 Samuel 24:9',13:'1 Kings 4:26',14:'2 Kings 24:8',15:'Mark 2:26',16:'Matthew 23:35',17:'Acts 7:16',18:'Matthew 1:17',19:'Mark 16:8',20:'Mark 1:2',
21:'Matthew 1:16',22:'Mark 15:32',23:'2 Samuel 6:23',24:'2 Samuel 8:4',25:'2 Samuel 10:18',26:'1 Kings 15:33',27:'Matthew 2:11',28:'Matthew 2:13',29:'Matthew 16:4',30:'1 Samuel 16:19',
31:'Numbers 33:38',32:'Mark 16:2',33:'Matthew 21:10',34:'Ezra 2:12',35:'Genesis 11:12',36:'Matthew 1:12',37:'Ezra 3:2',38:'John 5:31',39:'Luke 18:35',40:'Matthew 26:34',
41:'Matthew 27:9',42:'Acts 7:14',43:'Hebrews 11:21',44:'Genesis 26:34',45:'Exodus 6:3',46:'Exodus 12:40',47:'1 Samuel 16:10',48:'2 Samuel 23:8',49:'2 Samuel 24:13',50:'1 Kings 7:26',
51:'1 Kings 9:28',52:'1 Kings 15:16',53:'2 Kings 23:29',54:'2 Kings 25:19',55:'2 Kings 25:27',56:'Matthew 21:18',57:'Mark 14:66',58:'Mark 16:1',59:'Acts 7:42',60:'Acts 7:15',
61:'Acts 15:15',62:'Romans 11:26',63:'Ephesians 4:8',64:'Hebrews 10:5',65:'Genesis 35:24',66:'Numbers 3:39',67:'Joshua 8:3',68:'1 Samuel 7:13',69:'2 Samuel 17:25',70:'2 Kings 8:25',
71:'2 Kings 9:27',72:'2 Kings 15:1',73:'2 Kings 15:33',74:'2 Kings 17:1',75:'2 Kings 16:7',76:'1 Chronicles 3:15',77:'2 Kings 25:17',78:'1 Chronicles 3:22',79:'Ezra 1:9',80:'Ezra 2:69',
81:'Ezra 2:5',82:'Ezra 2:6',83:'Ezra 2:8',84:'Ezra 2:11',85:'Ezra 2:13',86:'Ezra 2:14',87:'Ezra 2:15',88:'Ezra 2:17',89:'Ezra 2:19',90:'Ezra 2:21',
91:'Ezra 2:28',92:'Ezra 2:33',93:'Ezra 2:35',94:'Ezra 2:41',95:'Ezra 2:42',96:'Ezra 2:60',97:'Ezra 2:65',98:'Matthew 21:16',99:'Matthew 12:17',100:'John 7:38',
101:'Acts 13:40',102:'1 Corinthians 3:19',103:'Hebrews 8:8',104:'James 4:5',105:'Numbers 4:3',106:'Numbers 10:21',107:'Numbers 2:2',108:'Deuteronomy 10:5',109:'2 Samuel 24:24',110:'2 Samuel 23:11',
111:'2 Kings 13:10',112:'2 Kings 15:8',113:'2 Kings 18:1',114:'Ezra 2:69'}
books=['Genesis','Exodus','Leviticus','Numbers','Deuteronomy','Joshua','Judges','Ruth','1 Samuel','2 Samuel','1 Kings','2 Kings','1 Chronicles','2 Chronicles','Ezra','Nehemiah',
'Matthew','Mark','Luke','John','Acts','Romans','1 Corinthians','2 Corinthians','Galatians','Ephesians','Hebrews','James']
def key(q):
    m=re.match(r'(.+) (\d+):(\d+)$', ref[q]); return (books.index(m.group(1)), int(m.group(2)), int(m.group(3)), q)
blocks={}
for part in open(all_path,encoding='utf-8').read().split('=== ')[1:]:
    k,b=part.split('\n',1); blocks[int(k.strip()[1:])]=b.rstrip('\n')
assert sorted(blocks)==list(range(1,115)) and sorted(ref)==list(range(1,115))
order=sorted(blocks, key=key)
pos={q:i+1 for i,q in enumerate(order)}
def sub(m):
    q=int(m.group(1)); return f"P2.{3*pos[q]-2+'abc'.index(m.group(2))}"
new=[]
for q in order: new+=re.sub(r'P2\.\[q(\d+)\]([abc])', sub, blocks[q]).split('\n')
assert not any('P2.[' in l for l in new)
lines=open(ms_path,encoding='utf-8').read().split('\n')
s=next(i for i,l in enumerate(lines) if l.startswith('### 7.6 '))
e=next(i for i,l in enumerate(lines) if l.startswith('### 7.7 '))
p2=next(i for i in range(s,e) if lines[i].startswith('P2: The Bible states two'))
p3=next(i for i in range(s,e) if lines[i].startswith('P3: A proposition and its negation'))
lines[p2]=re.sub(r'\(any one of [^)]*\)', '(any one of '+', '.join(f"P2.{3*i-2}–P2.{3*i}" for i in range(1,115))+')', lines[p2])
lines[p2+1:p3]=new
# update the reference in 30.5 to the "told no one" pair (old q19)
n=3*pos[19]-2
old='(Mark 16:8; 7.6, P2.55–P2.57)'
assert sum(l.count(old) for l in lines)==1
lines=[l.replace(old, f'(Mark 16:8; 7.6, P2.{n}–P2.{n+2})') for l in lines]
e2=next(i for i,l in enumerate(lines) if l.startswith('### 7.7 '))
sec=lines[s:e2]
defined=set(); errs=[]
for l in sec:
    m=re.match(r'( *)(P2(?:\.\d+)+): ',l)
    if m:
        lab=m.group(2)
        if len(m.group(1))!=4*lab.count('.'): errs.append('indent '+lab)
        if lab in defined: errs.append('dup '+lab)
        defined.add(lab)
for l in sec:
    for par in re.findall(r'\(([^()]*)\)\\?$', l):
        for r in re.findall(r'(?<![\d.])(P2(?:\.\d+)+)', par):
            if r not in defined: errs.append('undef '+r)
for i in range(1,115):
    if not any(l.strip()==f"P2.{3*i}: The second requires the negation of the first.\\" for l in sec): errs.append(f'missing c {3*i}')
print('errors:', errs or 'none'); print('told-no-one pair now P2.%d–P2.%d'%(n,n+2))
print('order:', ' '.join(ref[q].rsplit(' ',1)[0] for q in order[:8]), '...')
open(out_path,'w',encoding='utf-8').write('\n'.join(lines))
open(sec_out,'w',encoding='utf-8').write('\n'.join(sec).rstrip('\n')+'\n')
