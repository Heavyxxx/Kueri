import math, numpy as np
import torch as t
class Dataset: pass
class TensorDataset(Dataset):
    def __init__(s,*a): assert all(len(x)==len(a[0]) for x in a),'Size mismatch between tensors';s.tensors=a
    def __len__(s): return len(s.tensors[0])
    def __getitem__(s,i): return tuple(x[i] for x in s.tensors)
class Subset(Dataset):
    def __init__(s,d,i): s.dataset=d;s.indices=i
    def __len__(s): return len(s.indices)
    def __getitem__(s,i): return s.dataset[s.indices[i]]
def _j(f):
    x=f[0]
    if isinstance(x,(tuple,list)): return [_j([y[i] for y in f]) for i in range(len(x))]
    if isinstance(x,t.Tensor): return t.stack(f)
    if isinstance(x,float): return t.tensor(f,dtype=t.float64)
    if isinstance(x,int): return t.tensor(f)
    return list(f)
class DataLoader:
    def __init__(s,dataset,batch_size=1,shuffle=False,drop_last=False,collate_fn=None): s.dataset=dataset;s.batch_size=batch_size;s.sh=shuffle;s.dl=drop_last;s.cf=collate_fn or _j
    def __len__(s): n=len(s.dataset);return n//s.batch_size if s.dl else math.ceil(n/s.batch_size)
    def __iter__(s):
        o=list(range(len(s.dataset)))
        if s.sh:
            t._r32();t._r32();q=((t._r32()%2097152)*2**32+t._r32())%2**32;r,g=t._A.r,t._A.sig;t.manual_seed(q);o=t._perm(len(o));t._A.r,t._A.sig=r,g
        for i in range(0,len(o),s.batch_size):
            l=o[i:i+s.batch_size]
            if s.dl and len(l)<s.batch_size: return
            yield s.cf([s.dataset[j] for j in l])
def random_split(d,l):
    n=len(d);p=t._perm(n)
    if all(x<=1 for x in l):
        q=[math.floor(x*n) for x in l]
        for j in range(n-sum(q)): q[j%len(q)]+=1
        l=q
    o=[];i=0
    for m in l: o.append(Subset(d,p[i:i+m]));i+=m
    return o
