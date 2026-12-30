"""Clientes de un gimnasio inventado, para el proyecto de la científica. Mismos datos siempre."""
import numpy as np, pandas as pd
def gente(seed,n):
    r=np.random.default_rng(seed)
    m=r.integers(1,37,n);v=r.poisson(7,n);q=r.binomial(3,.18,n);pa=r.choice([399,549,749],n)
    z=.75-.05*m-.33*v+1.2*q+.001*pa
    y=(r.random(n)<1/(1+np.exp(-z))).astype(int)
    en=y*(r.random(n)<.9)
    return pd.DataFrame(dict(meses=m,visitas=v,quejas=q,paga=pa,encuesta=en,se_fue=y)).to_csv(index=False)
