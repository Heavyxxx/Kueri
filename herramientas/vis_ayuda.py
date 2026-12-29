"""Atajos para el planeta Visualización."""
import lim_ayuda as LA
from lim_ayuda import *
IPL='import matplotlib.pyplot as plt\n'
def gr(pide,sol,ops,pista,di,**k): return el(pide,sol,list(ops),pista,di,gop=list(ops.values()),**k)   # elegir entre gráficas
def D(a,b=None,pd=0):                                                    # datos dados y segundo juego de datos
  im=('import pandas as pd\n' if pd else '')+IPL
  return dict(antes=(im+a).rstrip('\n'),**(dict(otro=(im+b).rstrip('\n')) if b else {}))
def F(a,b=None,mas=''):                                                  # datos que vienen en un archivo
  return dict(antes=IP+IPL+'df = pd.read_csv("datos.csv")'+mas,archivos={'datos.csv':a},**(dict(otros={'datos.csv':b}) if b else {}))
TEC=['plt.','"','(',')','[',']','=',',','plot(','bar(','barh(','scatter(','hist(','title(','xlabel(','ylabel(','color=','label=','legend()','bins=','marker=','"--"','ylim(','grid(','ax','.','df','True','False','{','}',':','0']
