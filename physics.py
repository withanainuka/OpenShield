import math

def intensity(I0, r, mu=0, x=0):
    if r == 0:
        return I0
    return (I0 / (r**2)) * math.exp(-mu * x)