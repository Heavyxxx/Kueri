"""Corre los comandos de cada lección en Kueri y en bash y git de verdad, y compara lo que sale y cómo queda todo.
Uso: python3 probar_git.py ../contenido/git-basico.json   (o sin nada, para los casos difíciles)"""
import json,subprocess,sys,os,re,shutil,hashlib,tempfile
JS=r"""const K=require(process.argv[1]);const E=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(E.map(e=>{const S=K.nueva();S.conf={'user.name':'Ana','user.email':'ana@kueri.mx'};const s=e.l.map(l=>K.paso(S,l,e).map(x=>x.t).join(''));return{s,S}})))"""
def kueri(E):
  p=subprocess.run(['node','-e',JS,os.path.abspath('../app/consola.js')],input=json.dumps(E),capture_output=True,text=True)
  if p.returncode: sys.exit(p.stderr[:3000])
  return json.loads(p.stdout)
def real(e):
  T=tempfile.mkdtemp();H=T+'/home/ana';os.makedirs(H);G=T+'/gc';N=T+'/nube';os.makedirs(N)
  cf="[user]\n name=Ana\n email=ana@kueri.mx\n[init]\n defaultBranch=main\n[log]\n decorate=short\n[pull]\n rebase=false\n[core]\n editor=true\n quotepath=false\n[advice]\n detachedHead=false\n skippedCherryPicks=false\n mergeConflict=false\n"
  sc="cd ~\n";n=0
  for i,l in enumerate(e['l']):
    d=f"@{1700000000+i*60} +0000";sc+=f"export GIT_AUTHOR_DATE='{d}' GIT_COMMITTER_DATE='{d}'\n"
    if l.startswith('nube '):
      u=l[5:].strip();n+=1;subprocess.run(['git','init','-q','--bare','-b','main',f'{N}/{n}.git'],check=True);cf+=f'[url "{N}/{n}.git"]\n insteadOf={u}.git\n insteadOf={u}\n';l=':'
    m=re.match(r'@(\w+) (.*)',l)
    if m: l=f"export GIT_AUTHOR_NAME={m[1]}; {m[2]}; unset GIT_AUTHOR_NAME"
    m=re.match(r'nano (.*)',l)
    if m: l="cat > "+m[1]+" <<'FINF'\n"+e.get('edita',{}).get(m[1].split('/')[-1],'')+"FINF\n"
    sc+=l+"\n__c=$?;printf '\\n@@@FIN@@@\\n';(exit $__c)\n"
  open(G,'w').write(cf);open(T+'/s.sh','w').write(sc)
  p=subprocess.run(['bash',T+'/s.sh'],env=dict(PATH=os.environ['PATH'],HOME=H,USER='ana',LC_ALL='C.UTF-8',GIT_CONFIG_GLOBAL=G,GIT_CONFIG_NOSYSTEM='1',GIT_MERGE_AUTOEDIT='no',GIT_PAGER='cat',GIT_TERMINAL_PROMPT='0'),stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
  s=[x.replace(T,'') for x in p.stdout.split('\n@@@FIN@@@\n')][:len(e['l'])]
  g=lambda d,*a:subprocess.run(['git','-C',d,*a],capture_output=True,text=True,env=dict(PATH=os.environ['PATH'],HOME=H,GIT_CONFIG_GLOBAL=G)).stdout
  fs={};rep={}
  for r,ds,ff in os.walk(H):
    if '.git' in ds: rep[r[len(T):]]=lee(g,r,ds.remove('.git'))
    for x in ds: fs[(r+'/'+x)[len(T):]]=None
    for x in ff: fs[(r+'/'+x)[len(T):]]=open(r+'/'+x).read()
  nb=[lee(g,f'{N}/{i+1}.git',0) for i in range(n)]
  shutil.rmtree(T);return s,fs,rep,nb
def lee(g,d,_):
  C={}
  for l in g(d,'log','--all','HEAD','--format=%H|%P|%an|%s').splitlines() or g(d,'log','--all','--format=%H|%P|%an|%s').splitlines():
    h,p,a,s=l.split('|',3);t=sorted((x.split('\t')[1],x.split()[2]) for x in g(d,'ls-tree','-r',h).splitlines());C[h]=(p.split(),re.sub(r' of \S+','',s),t,a)
  M={}
  def f(h):
    if h not in M: M[h]=hashlib.sha1(json.dumps([C[h][1],C[h][2],C[h][3],[f(p) for p in C[h][0]]]).encode()).hexdigest()[:8]
    return M[h]
  R=dict(l.split(' ') for l in g(d,'for-each-ref','--format=%(refname) %(if)%(*objectname)%(then)%(*objectname)%(else)%(objectname)%(end)').splitlines())
  return dict(head=g(d,'symbolic-ref','--short','HEAD').strip(),ramas={k[11:]:f(v) for k,v in R.items() if k.startswith('refs/heads/')},rem={k[13:]:f(v) for k,v in R.items() if k.startswith('refs/remotes/') and not k.endswith('/HEAD')},tags={k[10:]:f(v) for k,v in R.items() if k.startswith('refs/tags/')},idx=sorted((l.split('\t')[1],l.split()[1]) for l in g(d,'ls-files','-s').splitlines() if l.split('\t')[0].endswith(' 0')),sta=len(g(d,'stash','list').splitlines()),con=sorted({l.split('\t')[1] for l in g(d,'ls-files','-u').splitlines()}))
blob=lambda t:hashlib.sha1(b'blob %d\0'%len(t.encode())+t.encode()).hexdigest()
def mio(r):
  O=r['obj'];M={}
  def f(h):
    if h not in M: M[h]=hashlib.sha1(json.dumps([re.sub(r' of \S+','',O[h]['m'].split('\n')[0]),sorted((k,blob(v)) for k,v in O[h]['t'].items()),O[h]['au'],[f(p) for p in O[h]['p']]]).encode()).hexdigest()[:8]
    return M[h]
  return dict(head=r.get('head') if not r.get('det') else '',ramas={k:f(v) for k,v in r['ramas'].items()},rem={k:f(v) for k,v in r.get('rem',{}).items()},tags={k:f(v['c']) for k,v in (r.get('tags') or {}).items()},idx=sorted((k,blob(v)) for k,v in r.get('idx',{}).items() if k not in r.get('con',[])),sta=len(r.get('sta',[])),con=sorted(r.get('con',[])))
def nor(t,l):
  t=re.sub(r'[\x01\x02]','',t);t=re.sub(r'(?m)^\S*s\.sh: line \d+: |^bash: (line \d+: )?|^\S+\.sh: line \d+: ','',t);t=re.sub(r'\b[0-9a-f]{7,40}\b','#',t);t=re.sub(r'https?://[^\s\'()]+|/nube/\d+(\.git)?','URL',t).replace('‘',"'").replace('’',"'").replace(', origin/HEAD','');t=re.sub(r'HEAD detached at .*','HEAD detached',t)
  v=[re.sub(r'\s+',' ',x).strip() for x in t.split('\n')];v=[x for x in v if x and not re.match(r"(hint:|Date:|Try '|remotes/origin/HEAD|The most similar|lfs$|If you are sure|U\t|U [a-z]|'git <command>|Use '--'|Previous HEAD|Initial commit$|No commits yet$|Preparing|Aborting$|Rebasing|Author:|Tagger:)",x)]
  if re.match(r'ls\b(?!.*-\w*[l1R])',l) and '|' not in l and '&&' not in l: v=sorted(' '.join(v).split())
  return sorted(v)
NOSALE=re.compile(r'^(git (clone|push|pull|fetch|config|rebase|gc)|nano|history|clear|nube|@|.*(--graph|ls -\w*l))')
def compara(E):
  mal=n=0;K=kueri(E)
  for e,k in zip(E,K):
    s,fs,rep,nb=real(e);S=k['S']
    for l,a,b in zip(e['l'],k['s'],s):
      n+=1
      if NOSALE.search(l) or l in e.get('nosale',()): continue
      if nor(a,l)!=nor(b,l): mal+=1;print('SALE DISTINTO',e['id'],'$',l,'\n   Kueri:',nor(a,l)[:14],'\n   real: ',nor(b,l)[:14])
    mf={p:(None if x.get('d') else x['t']) for p,x in S['fs'].items() if p not in('/','/home','/home/ana') and not p.endswith('/.git')}
    ha=lambda D:{k:re.sub(r'(>>>>>>> )[0-9a-f]{40}',r'\1#',v) if v else v for k,v in D.items()};mf=ha(mf);fs=ha(fs)
    if mf!=fs: mal+=1;print('ARCHIVOS DISTINTOS',e['id'],[(p,mf.get(p,'-'),fs.get(p,'-')) for p in {*mf,*fs} if mf.get(p,'-')!=fs.get(p,'-')][:4])
    if {*rep}!={*S['rep']}: mal+=1;print('REPOS DISTINTOS',e['id'],[*rep],[*S['rep']])
    else:
      for d in rep:
        m=mio(S['rep'][d])
        for c in m:
          if m[c]!=rep[d][c]: mal+=1;print('GIT DISTINTO',e['id'],d,c,'\n   Kueri:',m[c],'\n   real: ',rep[d][c])
    for u,x in zip(nb,S['nube'].values()):
      m=mio(x)
      if m['ramas']!=u['ramas'] or m['tags']!=u['tags']: mal+=1;print('NUBE DISTINTA',e['id'],m['ramas'],u['ramas'],m['tags'],u['tags'])
  return mal,n
if __name__=='__main__':
  if len(sys.argv)<2:
    from casos_git import E
  else:
    P=json.load(open(sys.argv[1]));E=[];from collections import Counter;c=Counter();mal=0;V=[]
    for L in P['lecciones']:
      for i,x in enumerate(L['intro']):
        if x.get('q') or x.get('pre'): E.append(dict(id=f"{L['id']} intro {i+1}",l=(x.get('pre') or [])+(['cd ~/'+x['cwd']] if x.get('cwd') else [])+(x.get('q') or []),edita=x.get('edita',{})))
      for x in L['ej']:
        c[x['tipo']]+=1
        for k in('pide','pista','di'):
          if not x.get(k): mal+=1;print('FALTA',k,x['id'])
        if x['tipo']=='consola' or x.get('pre'): E.append(dict(id=x['id'],l=(x.get('pre') or [])+(['cd ~/'+x['cwd']] if x.get('cwd') else [])+(x.get('sol') if x['tipo']=='consola' else x.get('q') or []),edita=x.get('edita',{})))
        if x['tipo']=='consola': V.append(x)
        if x['tipo']=='elegir' and (x['sol'] not in x['op'] or len(set(x['op']))!=len(x['op'])): mal+=1;print('OPCIONES',x['id'])
        if x['tipo']=='ordenar' and sorted(x['sol'])!=sorted(x['bl']): mal+=1;print('ORDEN',x['id'])
    # la solución debe pasar, y no hacer nada no debe pasar
    r=subprocess.run(['node','-e',r"""const K=require(process.argv[1]);JSON.parse(require('fs').readFileSync(0,'utf8')).forEach(x=>{const S=K.prepara(x);const v=x.sol.map(l=>K.sal(K.paso(S,l,x)));const j=K.juzga(x,S,v);if(!j.ok)console.log('LA SOLUCIÓN NO PASA',x.id,j.m);const T=K.prepara(x),k=K.juzga(x,T,[]);if(k.ok)console.log('PASA SIN HACER NADA',x.id);if(process.env.VER)console.log(x.id,'|',k.m)})""",os.path.abspath('../app/consola.js')],input=json.dumps(V),capture_output=True,text=True);print(r.stdout+r.stderr[:2000],end='');mal+=len([l for l in r.stdout.splitlines() if ' | ' not in l])+bool(r.returncode)
  m,n=compara(E)
  if len(sys.argv)>1: m+=mal;print('ejercicios',sum(c.values()),dict(c),end=' | ')
  print('comandos comparados con bash y git reales',n,'| problemas',m);sys.exit(m>0)
