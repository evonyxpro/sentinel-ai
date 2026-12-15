import streamlit as st
from experiment import dataset, train, federate, metrics
st.title("Sentinel AI | Federated learning laboratory")
n=st.slider("Samples per client",100,1000,300)
shift=st.slider("Client distribution shift",0.0,3.0,1.0)
rounds=st.slider("Federated rounds",1,50,20)
clients=[dataset(i,n,s) for i,s in enumerate([-shift,0,shift])]
test=dataset(100,1000)
models={"Local":train([0]*4,clients[0],rounds*5),"Federated":federate(clients,rounds),"Centralized":train([0]*4,sum(clients,[]),rounds*5)}
st.bar_chart({k:metrics(w,test)["f1"] for k,w in models.items()})
st.json({k:metrics(w,test) for k,w in models.items()})
st.caption("Synthetic classification only; not validated on network traffic.")
