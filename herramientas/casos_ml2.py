"""Más casos de scikit-learn: bosques, grupos, textos, búsquedas. Mismo método que casos_ml.py."""
import json,subprocess,io,contextlib,warnings;warnings.filterwarnings('ignore')
B='''import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split, cross_val_score, KFold, GridSearchCV, TimeSeriesSplit, GroupKFold, StratifiedKFold
from sklearn.linear_model import LinearRegression, Ridge, Lasso, LogisticRegression
from sklearn.neighbors import KNeighborsClassifier, NearestNeighbors
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor, GradientBoostingRegressor, GradientBoostingClassifier, VotingClassifier
from sklearn.preprocessing import StandardScaler, PolynomialFeatures, OneHotEncoder, OrdinalEncoder
from sklearn.impute import SimpleImputer
from sklearn.compose import ColumnTransformer, make_column_transformer
from sklearn.pipeline import make_pipeline, Pipeline
from sklearn.cluster import KMeans, DBSCAN
from sklearn.decomposition import PCA
from sklearn.naive_bayes import GaussianNB, MultinomialNB
from sklearn.svm import SVC
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.metrics import silhouette_score, balanced_accuracy_score, log_loss, brier_score_loss, average_precision_score, precision_recall_curve
from sklearn.inspection import permutation_importance
df=pd.DataFrame({"m":[50,62,71,85,90,104,118,125,140,152],"c":[1,2,1,2,3,2,3,3,4,4],"r":[8.1,9.7,10.9,13.2,14.1,16.0,18.4,19.1,22.3,23.6],"s":[0,0,0,1,0,1,1,0,1,1],"z":["a","b","a","b","b","a","b","a","b","b"],"v":[1.0,None,3,4,None,6,7,8,9,10]})
X=df[["m","c"]];y=df["r"];s=df["s"]
G=np.array([[1,1],[1.2,.8],[.9,1.3],[5,5],[5.2,4.7],[4.8,5.3],[9,1],[9.3,1.2],[8.7,.8]])
T=["el café está rico","el pan está duro","café y pan","muy rico el pan","servicio lento y duro"]
'''
C='''print(PolynomialFeatures(degree=2).fit_transform(X[:2]),PolynomialFeatures(2,include_bias=False).fit(X).get_feature_names_out())
print(PolynomialFeatures(degree=3,include_bias=False).fit_transform(X[["c"]])[:3],PolynomialFeatures(2,interaction_only=True).fit(X).get_feature_names_out())
m=make_pipeline(PolynomialFeatures(2,include_bias=False),LinearRegression()).fit(X[["m"]],y);print(m.predict([[100]]).round(2),round(m.score(X[["m"]],y),4))
print(SimpleImputer(strategy="median").fit_transform(df[["v","m"]])[:3]);print(SimpleImputer().fit(df[["v"]]).statistics_);print(SimpleImputer(strategy="most_frequent").fit_transform(df[["z"]])[:2]);print(SimpleImputer(strategy="constant",fill_value=0).fit_transform(df[["v"]])[:2])
SimpleImputer().fit(df[["z"]])
e=OneHotEncoder(sparse_output=False).fit(df[["z"]]);print(e.transform(df[["z"]])[:2],e.get_feature_names_out(),e.categories_)
e=OneHotEncoder(handle_unknown="ignore",sparse_output=False).fit(df[["z"]]);print(e.transform(pd.DataFrame({"z":["b","q"]})))
OneHotEncoder(sparse_output=False).fit(df[["z"]]).transform(pd.DataFrame({"z":["q"]}))
print(OrdinalEncoder(categories=[["b","a"]]).fit_transform(df[["z"]])[:3].tolist())
t=ColumnTransformer([("n",StandardScaler(),["m"]),("k",OneHotEncoder(),["z"])]);print(t.fit_transform(df)[:3].round(2),t.get_feature_names_out())
t=make_column_transformer((StandardScaler(),["m","c"]),(OneHotEncoder(drop="first"),["z"]),remainder="passthrough");print(t.fit_transform(df[["m","c","z","r"]])[:2].round(2),t.get_feature_names_out())
t=make_column_transformer((make_pipeline(SimpleImputer(),StandardScaler()),["v","m"]),(OneHotEncoder(handle_unknown="ignore"),["z"]));m=make_pipeline(t,LogisticRegression()).fit(df,s);print(m.predict(df),m.predict_proba(df)[:3].round(2))
t=ColumnTransformer([("n",StandardScaler(),["mm"])]);t.fit(df)
g=GridSearchCV(KNeighborsClassifier(),{"n_neighbors":[1,3,5]},cv=2);g.fit(X,s);print(g.best_params_,round(g.best_score_,3),g.cv_results_["mean_test_score"].round(3),g.best_estimator_,g.score(X,s))
g=GridSearchCV(Ridge(),{"alpha":[.1,1,10],"fit_intercept":[True,False]},cv=5,scoring="neg_mean_absolute_error").fit(X,y);print(g.best_params_,round(g.best_score_,3),len(g.cv_results_["params"]),g.cv_results_["params"][1],g.cv_results_["rank_test_score"])
g=GridSearchCV(make_pipeline(StandardScaler(),KNeighborsClassifier()),{"kneighborsclassifier__n_neighbors":[1,3]},cv=2).fit(X,s);print(g.best_params_,g.predict(X))
GridSearchCV(Ridge(),{"alfa":[1]}).fit(X,y)
for a,b in TimeSeriesSplit(n_splits=3).split(X):print(a,b)
for a,b in TimeSeriesSplit(n_splits=2,test_size=2,gap=1).split(X):print(a,b)
for a,b in GroupKFold(n_splits=3).split(X,y,groups=[1,1,2,2,2,3,3,4,4,4]):print(a,b)
print(cross_val_score(LinearRegression(),X,y,cv=GroupKFold(3),groups=[1,1,2,2,2,3,3,4,4,4]).round(3))
m=GradientBoostingRegressor(n_estimators=50,random_state=0).fit(X[["m"]],y);print(m.predict([[100],[60]]).round(3),round(m.score(X[["m"]],y),4),m.train_score_[:3].round(3))
m=GradientBoostingRegressor(n_estimators=20,learning_rate=.3,max_depth=1,random_state=0).fit(X[["m"]],y);print(m.predict(X[["m"]]).round(2))
m=GradientBoostingClassifier(n_estimators=20,max_depth=2,random_state=0).fit(X[["m"]],s);print(m.predict(X[["m"]]),m.predict_proba(X[["m"]])[:4].round(3))
m=RandomForestClassifier(n_estimators=100,random_state=0).fit(G,[0,0,0,1,1,1,2,2,2]);print(m.predict([[1,1],[5,5],[9,1]]),m.score(G,[0,0,0,1,1,1,2,2,2]))
m=RandomForestRegressor(n_estimators=200,random_state=0).fit(X[["m"]],y);print(m.predict([[100]]).round(-1),len(m.feature_importances_))
v=VotingClassifier([("a",KNeighborsClassifier(3)),("b",LogisticRegression()),("c",DecisionTreeClassifier(max_depth=1))]).fit(X[["m"]],s);print(v.predict(X[["m"]]),v.score(X[["m"]],s))
v=VotingClassifier([("a",KNeighborsClassifier(3)),("b",LogisticRegression())],voting="soft").fit(X[["m"]],s);print(v.predict(X[["m"]]))
m=GaussianNB().fit(X,s);print(m.predict(X),m.predict_proba(X)[:3].round(3),m.theta_)
c=CountVectorizer();M=c.fit_transform(T);print(c.get_feature_names_out(),M.toarray(),M.shape)
c=CountVectorizer(stop_words=["el","y"],ngram_range=(1,2),min_df=1,max_features=5);print(c.fit_transform(T).toarray(),c.get_feature_names_out())
c=TfidfVectorizer();print(c.fit_transform(T).toarray().round(2),c.idf_.round(2))
m=make_pipeline(CountVectorizer(),MultinomialNB()).fit(T,["bien","mal","bien","bien","mal"]);print(m.predict(["pan rico","todo duro y lento"]),m.predict_proba(["pan rico"]).round(3))
m=make_pipeline(TfidfVectorizer(),LogisticRegression()).fit(T,[1,0,1,1,0]);print(m.predict(["pan rico","lento"]))
CountVectorizer().fit("hola mundo")
m=SVC(kernel="linear").fit(G[:6],[0,0,0,1,1,1]);print(m.predict([[2,2],[4,4]]),m.support_,m.support_vectors_,m.coef_.round(3),m.intercept_.round(3),m.n_support_)
m=SVC().fit(G,[0,0,0,1,1,1,2,2,2]);print(m.predict(G),m.score(G,[0,0,0,1,1,1,2,2,2]))
m=SVC(C=10,gamma=.01).fit(X,s);print(m.predict(X),m.decision_function(X).round(1))
k=KMeans(n_clusters=3,random_state=0).fit(G);print(k.labels_,k.cluster_centers_.round(2),round(k.inertia_,3),k.predict([[5,5]]))
k=KMeans(n_clusters=2,random_state=42,n_init=10).fit(G);print(k.labels_,round(k.inertia_,3))
for i in range(9):print(KMeans(n_clusters=3,random_state=i).fit_predict(G),round(KMeans(4,random_state=i,n_init=3).fit(X*1.013+X**2*.0007).inertia_,2))
for i in [2,3]:print(i,round(silhouette_score(G,KMeans(i,random_state=0,n_init=10).fit_predict(G)),3))
d=DBSCAN(eps=1,min_samples=2).fit(np.vstack([G,[[20,20]]]));print(d.labels_,DBSCAN(eps=.3,min_samples=3).fit_predict(G))
p=PCA(n_components=1).fit(X);print(p.components_.round(3),p.explained_variance_ratio_.round(3),p.transform(X)[:3].round(2),p.inverse_transform(p.transform(X))[:2].round(2))
p=PCA().fit(StandardScaler().fit_transform(df[["m","c","r"]]));print(p.explained_variance_ratio_.round(3),p.components_.round(2),PCA(.95).fit_transform(X).shape)
n=NearestNeighbors(n_neighbors=2,metric="cosine").fit(G);d,i=n.kneighbors([[1,1]]);print(d.round(3),i[0][0] in [0,1,2,3,4,5])
print(cosine_similarity(G[:3]).round(3),cosine_similarity([[1,0]],[[0,1],[1,1]]).round(2))
m=LinearRegression().fit(X,y);r=permutation_importance(m,X,y,n_repeats=5,random_state=0);print(r.importances_mean.round(4),r.importances_std.round(4))
m=KNeighborsClassifier(3).fit(X.values,s);r=permutation_importance(m,X.values,s,n_repeats=10,random_state=1);print(r.importances_mean.round(3))
print(balanced_accuracy_score([0,0,0,1],[0,0,0,0]),round(log_loss([1,0,1],[.9,.2,.6]),4),round(brier_score_loss([1,0,1],[.9,.2,.6]),4),round(average_precision_score([1,0,1,0,0],[.9,.8,.6,.3,.1]),4))
a,b,c=precision_recall_curve([1,0,1,0,0],[.9,.8,.6,.3,.1]);print(a.round(2),b,c)
m=LogisticRegression(class_weight="balanced").fit(X[["m"]],[0,0,0,0,0,0,0,0,1,1]);print(m.predict_proba(X[["m"]])[:,1].round(2))
print(DecisionTreeClassifier(max_depth=1,class_weight={0:1,1:5},random_state=0).fit(X[["m"]],s).predict(X[["m"]]))
print(cross_val_score(make_pipeline(StandardScaler(),LogisticRegression()),X,s,cv=5,scoring="roc_auc"))
print(cross_val_score(KNeighborsClassifier(3),X,s,cv=StratifiedKFold(5)).mean())
print(GridSearchCV(Ridge(),{"alpha":[1]}).fit(X,y).predict(X)[:2].round(2))
m=RandomForestClassifier(n_estimators=40,random_state=0).fit(X,s);print(m.predict_proba(X).round(3),m.feature_importances_.round(4))
m=RandomForestClassifier(n_estimators=25,max_depth=2,random_state=3,oob_score=True).fit(df[["m","c","r"]],s);print(m.predict_proba(df[["m","c","r"]])[:,1].round(3),m.oob_score_)
m=RandomForestRegressor(n_estimators=30,random_state=5).fit(X,y);print(m.predict(X).round(3),m.feature_importances_.round(3))
m=RandomForestRegressor(n_estimators=30,max_features="sqrt",min_samples_leaf=2,random_state=5).fit(X,y);print(m.predict(X).round(3))
print(cross_val_score(RandomForestClassifier(n_estimators=20,random_state=1),X,s,cv=5))
m=GradientBoostingRegressor(n_estimators=20,random_state=1).fit(X,y);print(m.predict(X).round(3),m.feature_importances_.round(3))
m=GradientBoostingClassifier(n_estimators=15,random_state=1,max_depth=2).fit(X,s);print(m.predict_proba(X)[:,1].round(3))
for i in range(6):print(DecisionTreeClassifier(random_state=i).fit(X,s).feature_importances_.round(3),DecisionTreeClassifier(random_state=i,max_leaf_nodes=3).fit(X,s).predict(X),DecisionTreeClassifier(random_state=i,max_depth=2,criterion="entropy").fit(X,s).predict(X))
print(RandomForestClassifier(n_estimators=30,class_weight="balanced",random_state=2).fit(X,[0,0,0,0,0,0,0,1,1,0]).predict_proba(X)[:,1].round(3))
print(RandomForestClassifier(n_estimators=10,max_depth=2,random_state=1))'''.split('\n')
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
  if (b.getvalue(),er)!=(s,t): mal+=1;print('DISTINTO',c,'\n--real',b.getvalue()[-600:],er,'\n--kueri',s[-600:],t,m)
print('casos',len(C),'| distintos',mal)
