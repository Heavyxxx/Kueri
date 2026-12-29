"""Álgebra lineal de Kueri contra numpy real (sin fijarse en el signo de los vectores propios, que es libre)."""
import json,subprocess,io,contextlib
B='import numpy as np\nX=np.array([[1.0,2],[3,5],[4,4],[6,9]])\nA=np.array([[4.0,1,0],[1,3,1],[0,1,2]])\n'
C='''print(np.cov(X.T).round(4))
print(np.cov(X, rowvar=False).round(4))
print(np.cov(X[:,0],X[:,1]).round(4))
print(np.linalg.eigvalsh(np.cov(X.T)).round(4))
print(np.linalg.eigvalsh(A).round(4))
v,V=np.linalg.eigh(A);print(np.abs(V).round(4),(V@np.diag(v)@V.T).round(3)+0)
v,V=np.linalg.eigh(np.array([[2,1],[1,2]]));print(v.round(3),np.abs(V).round(3))
U,S,V=np.linalg.svd(X,full_matrices=False);print(S.round(4),np.abs(V).round(4),(U@np.diag(S)@V).round(3))
print(np.linalg.svd(X,compute_uv=False).round(4))
U,S,V=np.linalg.svd(X.T,full_matrices=False);print((U@np.diag(S)@V).round(3),U.shape,V.shape)
print(np.linalg.svd(np.array([[1,2],[2,4]]),compute_uv=False).round(4))
print(np.diag(np.array([1,2])),np.diag(A))
print(np.linalg.norm(X,axis=1).round(4),np.linalg.norm(X,axis=0).round(4))
print(np.linalg.norm(X[0],1),np.linalg.norm(X[0],np.inf),np.linalg.norm(X))
print(np.linalg.norm(X,axis=1,keepdims=True).shape)
print(np.linalg.matrix_power(np.array([[1,1],[0,1]]),3),np.linalg.matrix_power(np.array([[.9,.1],[.5,.5]]),50).round(4))
print(np.linalg.matrix_rank(X),np.linalg.matrix_rank(np.array([[1,2],[2,4]])))'''.split('\n')
js="const K=require('../app/pyplot.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(c=>{const r=K.corre(c);return[r.sale,r.err&&r.err.tipo+' '+r.err.msg]})))"
R=json.loads(subprocess.run(['node','-e',js],input=json.dumps([B+c.replace(';','\n') for c in C]),capture_output=True,text=True,check=True).stdout);mal=0
for c,(s,e) in zip(C,R):
  b=io.StringIO()
  with contextlib.redirect_stdout(b): exec(B+c.replace(';','\n'),{})
  if b.getvalue()!=s: mal+=1;print('DISTINTO',c,'\n',b.getvalue(),'\n',s,e)
print('casos',len(C),'| distintos',mal)
