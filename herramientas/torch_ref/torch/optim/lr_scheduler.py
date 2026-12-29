import math
class _S:
    def __init__(s,o): s.o=o;s.b=[g['lr'] for g in o.param_groups];s.t=0
    def step(s):
        s.t+=1
        for g,b in zip(s.o.param_groups,s.b): g['lr']=s.f(b,s.t)
    def get_last_lr(s): return [g['lr'] for g in s.o.param_groups]
class StepLR(_S):
    def __init__(s,o,step_size,gamma=.1): super().__init__(o);s.f=lambda b,t:b*gamma**(t//step_size)
class ExponentialLR(_S):
    def __init__(s,o,gamma): super().__init__(o);s.f=lambda b,t:b*gamma**t
class CosineAnnealingLR(_S):
    def __init__(s,o,T_max,eta_min=0): super().__init__(o);s.f=lambda b,t:eta_min+(b-eta_min)*(1+math.cos(math.pi*t/T_max))/2
class LambdaLR(_S):
    def __init__(s,o,lr_lambda): super().__init__(o);s.f=lambda b,t:b*lr_lambda(t)
