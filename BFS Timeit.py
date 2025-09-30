import timeit

setUp="""import math
import random
class Graph:
    
   
    def __init__(self, V, E, directed):
        self.aList = []
        
        for v in range(len(V)):
            self.aList.append([])
            
        for e in E:
            self.addEdge(e[0], e[1], directed)

    def addEdge(self, v1, v2, directed):
        if not directed: 
            self.aList[v1].append(v2)
            self.aList[v2].append(v1)
        else:
            self.aList[v1].append(v2)       

    def printGraph(self):
        count = 0
        for v in self.aList:
            print(count, ": ", v)
            count =  count + 1

    def degree(self, v):
        return len(self.aList[v])

    def BFS(self, s):
        color = []
        d = []
        pi = []

        for v in range(len(self.aList)):
            if v != s:
                color.append("white")
                d.append(math.inf)
                pi.append(None)
            else:
                color.append("grey")
                d.append(0)
                pi.append(None)
        Q = []
        Q.append(s)
        while len(Q) != 0:
            u = Q.pop(0)
            for v in self.aList[u]:
                if color[v] == "white":
                    color[v] = "grey"
                    d[v] = d[u] + 1
                    pi[v] = u
                    Q.append(v)
            color[u] = "black"
        return color, d, pi"""

if __name__ == "__main__":
    BFS1edge= """V = [0,1,2,3]
E = [(0, 1)]
g = Graph(V, E, False)
g.BFS(0)"""
    
    BFS2edge= """V = [0,1,2,3]
E = [(0, 1), (0, 2)]
g = Graph(V, E, False)
g.BFS(0)"""
    
    BFS3edge= """V = [0,1,2,3]
E = [(0, 1), (0, 2), (0, 3)]
g = Graph(V, E, False)
g.BFS(0)"""
    
    BFS4edge= """V = [0,1,2,3]
E = [(0, 1), (0, 2), (0, 3), (1,2)]
g = Graph(V, E, False)
g.BFS(0)"""
    
    BFS5edge= """V = [0,1,2,3]
E = [(0, 1), (0, 2), (0, 3), (1,2), (1,3)]
g = Graph(V, E, False)
g.BFS(0)"""
    
    BFS6edge= """V = [0,1,2,3]
E = [(0, 1), (0, 2), (0, 3), (1,2), (1,3), (2,3)]
g = Graph(V, E, False)
g.BFS(0)"""

print("BFS on 1 edge: ", timeit.timeit(setup = setUp, stmt = BFS1edge, number=1000000))
print("BFS on 2 edge: ", timeit.timeit(setup = setUp, stmt = BFS2edge, number=1000000))
print("BFS on 3 edge: ", timeit.timeit(setup = setUp, stmt = BFS3edge, number=1000000))
print("BFS on 4 edge: ", timeit.timeit(setup = setUp, stmt = BFS4edge, number=1000000))
print("BFS on 5 edge: ", timeit.timeit(setup = setUp, stmt = BFS5edge, number=1000000))
print("BFS on 6 edge: ", timeit.timeit(setup = setUp, stmt = BFS6edge, number=1000000))
