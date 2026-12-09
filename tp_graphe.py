#1. On peut modéliser un graphe en python en utilisant les classes, les tableaux numpy ou les dictionnaires . 
#EXO1
import json

G = {
    'a': {'b': 7, 'd': 9, 'c': 14},
    'b': {'d': 10, 'e': 15},
    'c': {'d': 2, 'f': 9},
    'd': {'e': 11},
    'e': {'f': 6},
    'f' : {},
}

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
    return d            


with open("data/graph-2.json") as f:
    g2ref = json.load(f) 
print (g2ref)
print(parse_graph("data/graph-2.csv"))
print(g2ref == parse_graph("data/graph-2.csv"))

with open("data/graph-3.json") as f:
    g3ref = json.load(f) 
print(parse_graph("data/graph-3.csv"))
print(g3ref)
print(g3ref == parse_graph("data/graph-3.csv"))

parse_graph("data/graph.csv") == G

print(parse_graph("data/graph.csv"))
#il faut rajouter un bloc au début de la fonction pour faire en sorte que celle ci fonctionne aussi avec les fichiers jason . 
# ce qui donnerait pour notre graphe témoin


#EXO2:
def number_vertices(graph):
    return (len((graph)))

# pour vérifier: doit retourner True

print (   number_vertices(G) == 6
and number_vertices(g2ref) == 6
and number_vertices(g3ref) == 7)

#ATTEIGNABILITE
# un graphe voisin de notre graphe témoin, mais avec des boucles
# parce que sinon c'est pas drôle

reach = parse_graph("data/reach.csv")


with open("data/reach.json") as f:
    reach = json.load(f)

reach_reachables = {'a': {'a', 'b', 'c', 'd', 'e', 'f'},
 'b': {'a', 'b', 'c', 'd', 'e', 'f'},
 'd': {'a', 'b', 'c', 'd', 'e', 'f'},
 'c': {'a', 'b', 'c', 'd', 'e', 'f'},
 'e': {'e', 'f'},
 'f': {'e', 'f'}}

for vertex, expected_reachables in reach_reachables.items():
    print(f"en partant de {vertex} → {expected_reachables}")

#EXO3: 
def reachables(graph, s):
    if s not in graph:
        return {}
    else : 
        avisiter=[s]
        visites=set()
        while len(avisiter)!= 0 :
            for sommet in avisiter :
                for key in graph[sommet]:
                    if key not in visites : 
                        visites.add(key)
                    if key in avisiter:
                        avisiter.remove(key)
    return (visites)

# pour le debug

# pareil mais orienté test et pas debug
# on teste le résultat sur chaque sommet

for vertex, expected_reachables in reach_reachables.items():
    print(f"en partant de {vertex} → {expected_reachables == reachables(reach_reachables, vertex)}")

#DIJKSTRA
import math

10**6 < math.inf

def shortest_distance(graph, a, b):
    v=dict()
    dist ={sommet : float('inf') for sommet in graph}
    dist['a']=0
    while len(v)< len(graph) :
        edges=set()
        for s in graph  :
            for s1, dist1 in reachables(graph, s).items():
                if s1 not in v :
                    edges.add(s1)
                    v.add(s1)
                    dist[s1]=min(dist[s1], graph[s][s1]+ dist[s])
        if not edges:
            return ("impasse")
        shortest_length = math.inf
        shortest_vertex = None
        for edge in edges:
            shortest_length = min(shortest_length, dist[edge])
            shortest_vertex = min(dist , key=dist.get)

        if shortest_vertex == b:
            return shortest_length 

# doit renvoyer True

shortest_distance(G, 'a', 'f') == 23
shortest_distance(G, 'a', 'e') == 20
shortest_distance(G, 'c', 'b') is None
