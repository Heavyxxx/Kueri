"""Casos de scikit-learn que se comparan con el scikit-learn de verdad."""
import json,subprocess,io,contextlib,warnings;warnings.filterwarnings('ignore')
B='''import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split, cross_val_score, KFold, StratifiedKFold
from sklearn.linear_model import LinearRegression, Ridge, Lasso, LogisticRegression
from sklearn.neighbors import KNeighborsClassifier, KNeighborsRegressor
from sklearn.tree import DecisionTreeClassifier, DecisionTreeRegressor, export_text
from sklearn.dummy import DummyClassifier, DummyRegressor
from sklearn.preprocessing import StandardScaler, MinMaxScaler
from sklearn.metrics import accuracy_score, confusion_matrix, precision_score, recall_score, f1_score, mean_absolute_error, mean_squared_error, root_mean_squared_error, r2_score, roc_auc_score, roc_curve, classification_report
from sklearn.pipeline import make_pipeline, Pipeline
df=pd.DataFrame({"m":[50,62,71,85,90,104,118,125,140,152],"c":[1,2,1,2,3,2,3,3,4,4],"r":[8.1,9.7,10.9,13.2,14.1,16.0,18.4,19.1,22.3,23.6],"s":[0,0,0,1,0,1,1,0,1,1],"z":["a","b","a","b","b","a","b","a","b","b"]})
X=df[["m","c"]];y=df["r"];s=df["s"]
'''
C='''print(train_test_split(list(range(10)),test_size=.3,random_state=0))
print(train_test_split(list(range(10)),random_state=42))
a,b,c,d=train_test_split(X,y,test_size=.2,random_state=1);print(a);print(d);print(b.index.tolist())
a,b=train_test_split(np.arange(12).reshape(6,2),test_size=2,random_state=7);print(a,b)
print(train_test_split(list(range(10)),test_size=.4,shuffle=False))
print(train_test_split(list(range(10)),test_size=.4,random_state=3,stratify=s))
print(train_test_split(list(range(9)),test_size=.33,random_state=5,stratify=[0,0,0,0,1,1,1,2,2]))
m=LinearRegression();m.fit(X,y);print(m.coef_.round(3),round(m.intercept_,3),m.predict(X).round(2),round(m.score(X,y),4))
m=LinearRegression().fit(X[["m"]],y);print(m.predict([[100]]).round(2),m)
print(LinearRegression(fit_intercept=False).fit(X,y).coef_.round(4))
print(Ridge(alpha=10).fit(X,y).coef_.round(4),Lasso(alpha=.5).fit(X,y).coef_.round(4))
m=LogisticRegression().fit(X,s);print(m.predict(X),m.predict_proba(X).round(2),m.classes_)
m=LogisticRegression(C=.1).fit(StandardScaler().fit_transform(X),s);print(m.coef_.round(2),m.intercept_.round(2),m.score(StandardScaler().fit_transform(X),s))
m=LogisticRegression(max_iter=1000).fit(X,df["z"]);print(m.predict(X[:3]),m)
m=LogisticRegression(max_iter=5000).fit(StandardScaler().fit_transform(X),[0,0,1,1,1,2,2,2,0,1]);print(m.predict_proba(StandardScaler().fit_transform(X)).round(1))
m=KNeighborsClassifier(n_neighbors=3).fit(X,s);print(m.predict(X),m.predict_proba(X[:3]).round(3),m)
print(KNeighborsRegressor(2).fit(X[["m"]],y).predict([[100],[60]]).round(3))
print(KNeighborsClassifier(n_neighbors=3,weights="distance").fit(X,s).predict_proba([[100,2]]).round(3))
d,i=KNeighborsClassifier(3).fit(X,s).kneighbors([[100,2]]);print(d.round(2),i)
m=DecisionTreeClassifier(max_depth=2,random_state=0).fit(X[["m"]],s);print(export_text(m,feature_names=["m"]),m.get_depth(),m.get_n_leaves(),m.predict([[80],[130]]),m.predict_proba([[80]]))
m=DecisionTreeClassifier(random_state=0).fit(X[["m"]],s);print(export_text(m),m.score(X[["m"]],s))
m=DecisionTreeRegressor(max_depth=2,random_state=0).fit(X[["m"]],y);print(export_text(m),m.predict([[100]]).round(3))
m=DecisionTreeClassifier(max_depth=3,random_state=0,criterion="entropy").fit(X[["m"]],df["z"]);print(export_text(m),m.classes_)
m=DecisionTreeClassifier(min_samples_leaf=3,random_state=0).fit(X[["m"]],s);print(export_text(m),m.feature_importances_)
m=DecisionTreeClassifier(max_leaf_nodes=3,random_state=0).fit(X[["m"]],s);print(export_text(m))
m=DummyClassifier(strategy="most_frequent").fit(X,s);print(m.predict(X),m.score(X,s),DummyRegressor().fit(X,y).predict(X[:2]).round(3))
e=StandardScaler();print(e.fit_transform(X).round(3)[:3],e.mean_,e.scale_.round(3));print(MinMaxScaler().fit_transform(X).round(2)[:3])
p=[0,1,0,1,0,1,0,0,1,1];print(confusion_matrix(s,p),accuracy_score(s,p),precision_score(s,p),recall_score(s,p),round(f1_score(s,p),3))
print(classification_report(s,[0,1,0,1,0,1,0,0,1,1]))
print(round(mean_absolute_error(y,y+1),3),round(mean_squared_error(y,y*1.1),3),round(root_mean_squared_error(y,y*1.1),3),round(r2_score(y,y*1.1),3))
print(roc_auc_score(s,[.1,.2,.3,.8,.4,.35,.9,.5,.6,.7]))
f,t,u=roc_curve(s,[.1,.2,.3,.8,.4,.35,.9,.5,.6,.7]);print(f,t,u)
print(confusion_matrix(["a","b","a"],["b","b","a"],labels=["b","a"]),round(f1_score([0,1,2,2],[0,2,2,2],average="macro"),3))
print(precision_score(["si","no"],["si","si"]))
print(precision_score(["si","no"],["si","si"],pos_label="si"))
print(cross_val_score(KNeighborsClassifier(3),X,s,cv=5))
print(cross_val_score(LinearRegression(),X,y,cv=5).round(3))
print(cross_val_score(LinearRegression(),X,y,cv=KFold(5,shuffle=True,random_state=0),scoring="neg_mean_absolute_error").round(3))
for a,b in KFold(3).split(X):print(a,b)
m=make_pipeline(StandardScaler(),KNeighborsClassifier(3));m.fit(X,s);print(m.predict(X),m.score(X,s))
m=Pipeline([("e",StandardScaler()),("m",LogisticRegression())]).fit(X,s);print(m.predict_proba(X[:3]).round(2),m.named_steps["m"].coef_.round(2))
print(cross_val_score(make_pipeline(StandardScaler(),KNeighborsClassifier(3)),X,s,cv=5).mean())
LinearRegression().predict(X)
LinearRegression().fit(df["m"],y)
LinearRegression().fit(X,y[:5])
LinearRegression().fit(df[["z"]],y)
LinearRegression().fit(X,y).predict([[1]])
LinearRegression().coef_
KNeighborsClassifier(n_neighbor=3)
KNeighborsClassifier(20).fit(X,s).predict(X)
LinearRegression().fit(X)
m=LinearRegression().fit(X,y);m.predict(df[["c","m"]])
LinearRegression().fit(pd.DataFrame({"a":[1,None]}),[1,2])
print(pd.get_dummies(df["z"][:3]));print(pd.get_dummies(df[["z","m"]][:3],dtype=int));print(pd.get_dummies(df[["m","z"]][:3],columns=["z"],drop_first=True,dtype=int))
print(np.bincount([1,1,0,3]))
from sklearn.model_selection import train_test_plit
m=LinearRegression().fit(X,y);m.predit(X)'''.split('\n')
js="const K=require('../app/aprende.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(c=>{try{const r=K.corre(c);return[r.sale,r.err&&r.err.tipo,r.err&&r.err.msg]}catch(e){return['','JS',e.stack.slice(0,500)]}})))"
P=[B+(c if c.startswith('for') else c.replace(';','\n')) for c in C]
o=subprocess.run(['node','-e',js],input=json.dumps(P),capture_output=True,text=True)
if o.returncode: raise SystemExit(o.stderr[-1500:])
mal=0
for c,p,(s,t,m) in zip(C,P,json.loads(o.stdout)):
  b=io.StringIO();er=None
  try:
    with contextlib.redirect_stdout(b): exec(p,{'__name__':'__main__'})
  except Exception as e: er=type(e).__name__
  if (b.getvalue(),er)!=(s,t): mal+=1;print('DISTINTO',c,'\n--real',b.getvalue()[-700:],er,'\n--kueri',s[-700:],t,m)
print('casos',len(C),'| distintos',mal)
