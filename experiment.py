import random, math, json
def sigmoid(z):
    return 1/(1+math.exp(-max(-40,min(40,z))))
def dataset(seed,n,shift=0):
    r=random.Random(seed)
    rows=[]
    for _ in range(n):
        x=[1,r.gauss(shift,1),r.gauss(0,1),r.gauss(0,1)]
        y=int(r.random()<sigmoid(-.5+1.8*x[1]+1.2*x[2]-.8*x[3]))
        rows.append((x,y))
    return rows
def train(w,rows,epochs=10):
    w=w[:]
    for _ in range(epochs):
        g=[0.0]*len(w)
        for x,y in rows:
            e=sigmoid(sum(a*b for a,b in zip(w,x)))-y
            for j in range(len(w)): g[j]+=e*x[j]
        w=[a-.3*b/len(rows) for a,b in zip(w,g)]
    return w
def federate(clients,rounds=20):
    w=[0.0]*4
    for _ in range(rounds):
        models=[train(w,c,5) for c in clients]
        total=sum(map(len,clients))
        w=[sum(m[j]*len(c) for m,c in zip(models,clients))/total for j in range(4)]
    return w
def metrics(w,rows):
    tp=tn=fp=fn=0
    for x,y in rows:
        p=int(sigmoid(sum(a*b for a,b in zip(w,x)))>=.5)
        tp+=p==y==1; tn+=p==y==0; fp+=p==1 and y==0; fn+=p==0 and y==1
    return dict(accuracy=(tp+tn)/len(rows),f1=2*tp/max(1,2*tp+fp+fn),false_positive_rate=fp/max(1,fp+tn))
def experiment():
    clients=[dataset(i,300,s) for i,s in enumerate([-1,0,1])]
    test=dataset(100,1000)
    return {k:metrics(w,test) for k,w in [('local',train([0]*4,clients[0],100)),('federated',federate(clients)),('centralized',train([0]*4,sum(clients,[]),100))]}
if __name__=='__main__': print(json.dumps(experiment(),indent=2))
