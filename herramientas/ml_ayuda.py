"""Atajos para el planeta Machine learning."""
import lim_ayuda as LA
from lim_ayuda import *
NPY='import numpy as np\n'
def zo(d,x,y,cl,t='',**k): return dict(t='zona',d=d,x=x,y=y,cl=cl,n0=t,**k)   # puntos por grupo y zonas de decisión
def ar(a,t='',**k): return dict(t='arbol',a=a,n0=t,**k)
def q(p,s,n): return dict(p=p,s=s,n=n)                                     # pregunta del árbol
def r(t,c=0): return dict(r=t,c=c)
def fu(f,x,y,t='',**k): return dict(t='func',f=f,x=x,y=y,n0=t,**k)
def SK(*m): return ''.join(f'from sklearn.{a} import {b}\n' for a,b in m)
LR=('linear_model','LinearRegression');LO=('linear_model','LogisticRegression');KN=('neighbors','KNeighborsClassifier');AR=('tree','DecisionTreeClassifier');TT=('model_selection','train_test_split');ES=('preprocessing','StandardScaler')
def F(imp,a,b=None,mas='',ini='import pandas as pd\n'): return dict(antes=(ini+SK(*imp)+'df = pd.read_csv("datos.csv")'+mas).rstrip('\n'),archivos={'datos.csv':a},**(dict(otros={'datos.csv':b}) if b else {}))
def Z(a,b=None,imp=(),ini=''): return dict(antes=(ini+SK(*imp)+a).rstrip('\n'),**(dict(otro=(ini+SK(*imp)+b).rstrip('\n')) if b else {}))
TEC=['.fit(','.predict(','.score(','X','y','X_train','X_test','y_train','y_test','(',')','[[',']]','[',']','=',',','"','print(','df','.','_','.round(','random_state=','test_size=','max_depth=','n_neighbors=','0','1','2','-','*']
