import numpy as np

#--------------input-------------
#x is gonna be a vector in R^30 (pen. pass_pen, ult, pass_ult)
# where pen and ult are in R^14:
#                  each of the form (is_C, is_V) where (1,0) = C, (0,1) = V, (0,0) = nothing
# pass_pen and pass_ult are either 0 or 1
#order of occupancy: C C C | V V | C C
#-----------output---------------
#y is a scalar, either 0 if ultimate or 1 if penultimate

x_hard_coded = ['cvc-cvc', 'vc-cvc', 'cvc-cv', 'vcc-cv', 'cvcc-cv', 'ccvc-cv', 'ccvv-cv',
                'vc-cv','vc-cvvc','cvc-cvvc','cvv-cvc','cvv-cv','ccvc-cvvc','cvc-cvcc', 'cvcc-cvc','ccvc-cvc', 'ccvcc-cv',
                'cvv-cvcc','cvvc-cv','ccvv-cvc','ccvvc-cv']
y_hard_coded = [1,1,1,1,1,1,1,1,0,0,1,1,0,0,1,1,1,0,1,1,1]

x_raw = []
for x in x_hard_coded:
    x = x.split('-')
    x_raw.append(x)

#print(x_raw) #[[,], [,], [,], ...]

x_handed_out = []
for raw in x_raw: #[]*2 -> []*30
    x = []
    pen, ult = raw
    for syll in (pen, ult):
        if syll.count('v')-2: onset, coda = syll.split('v'); count = 1
        else: onset, _, coda = syll.split('v'); count = 2
        x+=([1,0]*len(onset)+[0,0]*(3-len(onset))+[0,1]*count+[0,0]*(2-count)+[1,0]*len(coda)+[0,0]*(2-len(coda))+[0]) #15 element per loop
    x_handed_out.append(x)
    
#we'll try [30,8,1]
x = np.array(x_handed_out)
y = np.array(y_hard_coded)

rng = np.random.default_rng(0) #ideally between 0 and 1 excluded
# (21,30) -> (21,8) -> (21,1)
W1 = rng.normal(0,np.sqrt(2/30),size = (30,8)) #he initialization  for 30 input values for relu
W2 = rng.normal(0,np.sqrt(2/8), size = (8,1)) #he init for 8 values
b1 = np.zeros((1,8)) #bias should technically be a matrix but we need the same vector for every single example, so a vector it is, it then stretches
b2 = np.zeros((1,1)) #this is, de facto, a vector

def forward(X):
    Z1 = X@W1 + b1 #logit
    A1 = np.maximum(0, Z1) #relu
    Z2 = A1@W2 + b2
    y_hat = 1/(1+np.exp(-Z2))
    return Z1, A1, y_hat

def cross_entropy_loss(y_hat, y): #cuz either a 0 or a 1
    #just to not trip over log(0), defined -infty a, idk, -15
    zero = 1e-12
    p = np.clip(y_hat, zero, 1-zero) #prediction should NOT be 0 (or 1)
    return -np.mean(y*np.log(p)+(1-y)*np.log(1-p)) #coolest formula ever btw

def backward(X, y, Z1, A1, y_hat, Z2):
    N = X.shape[0] #lowkey that might change
    
    dZ2 = y_hat - y
    dW2 = (A1.T@dZ2)/N
    db2 = np.sum(dZ2, axis=0, keepdims=True)/N
    
    dA1 = dZ2@W2.T
    dZ1 = dA1*(Z1>0) #hadamard + relu'=(1 if x>0 else 0) so theres that
    dW1 = (X.T@dZ1)/N
    db1 = np.sum(dZ1, axis=0, keepdims=True)/N
    return dW1, db1, dW2, db2

y = np.array(y, dtype=float).reshape(-1, 1)  # shape: (N, 1)
lr = 0.1
epochs = 2000

for epoch in range(1, epochs + 1):
    Z1, A1, y_hat = forward(x)
    dW1, db1, dW2, db2 = backward(x, y, Z1, A1, y_hat, W2)

    W1 -= lr * dW1
    b1 -= lr * db1
    W2 -= lr * dW2
    b2 -= lr * db2

    if epoch % 400 == 0 or epoch == 1:
        loss = cross_entropy_loss(y_hat, y)
        preds = (y_hat >= 0.5).astype(float)
        acc = np.mean(preds == y)
        print(f"epoch {epoch:4d} | loss: {loss:.4f} | acc: {acc:.3f}")
    
print(W1, b1, W2, b2)
