from physics import intensity

def min_thickness(I0, r, mu, I_safe, step=0.1, max_x=100.0):
    x = 0.0
    while x <= max_x:
        I = intensity(I0, r, mu, x)
        if I <= I_safe:
            return x, I
        x += step
    return None, None