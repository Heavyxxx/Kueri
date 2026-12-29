import math
def zeros_(t): return t.zero_()
def ones_(t): return t.fill_(1)
def constant_(t,v): return t.fill_(v)
def normal_(t,mean=0,std=1): return t.normal_(mean,std)
def uniform_(t,a=0,b=1): return t.uniform_(a,b)
def xavier_uniform_(t): b=math.sqrt(6/sum(t.v.shape));return t.uniform_(-b,b)
def kaiming_uniform_(t,nonlinearity=None): b=math.sqrt(6/t.v.shape[1]);return t.uniform_(-b,b)
