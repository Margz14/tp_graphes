#1. On peut modéliser un graphe en python en utilisant les classes, les tableaux numpy ou les dictionnaires . 
#EXO1
import json

def parse_graph(name : str ):
    if name.endswith('.json'): 
        with open(filename,'r') as f:
            d= json.load(f)
    elif name.endswith('.csv'):
        d=dict()
        with open(name,'r') as f :
            for line in f :
                l=line.split(',')
                if l[0] not in d: 
                    d[l[0]]= {l[1]:int(l[2])}
                else: 
                    d[l[0]][l[1]]=int(l[2])
                if l[1] not in d: 
                    d[l[1]]= {l[0]:int(l[2])}
                else: 
                    d[l[1]][l[0]]=int(l[2])
    return d            


with open("data/graph-2.json") as f:
    g2ref = json.load(f) 
print(g2ref == parse_graph("data/graph-2.csv"))

with open("data/graph-3.json") as f:
    g3ref = json.load(f) 
print(g3ref == parse_graph("data/graph-3.csv"))

print(parse_graph("data/graph.csv"))
#il faut rajouter un bloc au début de la fonction pour faire en sorte que celle ci fonctionne aussi avec les fichiers jason . 

