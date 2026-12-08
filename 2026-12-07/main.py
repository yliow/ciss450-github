"""
learning an AND gate using neuron
"""

def grad_desc(w, gamma=0.01):
    w0, w1, w2 = w
    return (w0 - (gamma / 4) * (4 * w0 + 2 * w1 + 2 * w2 - 1),
            w1 - (gamma / 4) * (2 * w0 + 2 * w1 + w2 - 1),
            w2 - (gamma / 4) * (2 * w0 + w1 + 2 * w2 - 1),
            )

def AND(x1, x2):
    return x1 & x2

def get_N(w):
    w0, w1, w2 = w
    def N(x):
        x1, x2 = x
        return w0 + w1 * x1 + w2 * x2
    return N

def E(N):
    s = 0
    for (x1, x2) in [(0,0), (0,1), (1,0), (1,1)]:
        s += 0.5 * (N((x1, x2)) - AND(x1, x2))**2
    return s

w = (0.1, -0.9, 0.55)
N = get_N(w)
print(E(N))
for i in range(10000):
    w = grad_desc(w, gamma=0.5)
    N = get_N(w)
    print(i, E(N), N((0,0)), N((0,1)), N((1,0)), N((1,1)))



    
