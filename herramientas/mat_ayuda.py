"""Atajos para el planeta Matemáticas."""
import lim_ayuda as LA
from lim_ayuda import *
NPY='import numpy as np\n'
def pl(t='',**k): return dict(t='plano',n0=t,**k)          # plano con flechas, puntos y rectas
def fu(f,x,y,t='',**k): return dict(t='func',f=f,x=x,y=y,n0=t,**k)   # curva
def v(x,y,n='',c=0,**k): return dict(v=[x,y],n=n,c=c,**k)
def N(a,b=None): return dict(antes=NPY+a.rstrip('\n'),**(dict(otro=NPY+b.rstrip('\n')) if b else {}))
def S(a,b=None): return dict(antes=a.rstrip('\n'),**(dict(otro=b.rstrip('\n')) if b else {}))
TEC=['np.','(',')','[',']',',','=','+','-','*','/','**','@','print(','np.array(','.sum()','.dot(','np.linalg.norm(','np.sqrt(','for','in','range(','round(','.T','.shape',':','0','1','2']
