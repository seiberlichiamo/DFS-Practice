import timeit

setUp = """import math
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

        def DFS(self, s):
                self.color = ["white"] * len(self.aList)
                self.d = [math.inf] * len(self.aList)     
                self.f = [math.inf] * len(self.aList)     
                self.pi = [None] * len(self.aList)
                self.topo = [None] * len(self.aList)

                self.time = 0
                
                self.order = []

                self.DFSVisit(s)

                for u in range(len(self.aList)):
                    if self.color[u] == "white":
                        self.DFSVisit(u)

                return self.color, self.d, self.pi, self.f

        def DFSVisit(self, u):
                self.time += 1
                self.d[u] = self.time
                self.color[u] = "grey"

                for v in self.aList[u]:
                    if self.color[v] == "white":
                        self.pi[v] = u
                        self.DFSVisit(v)
                
                self.color[u] = "black"
                self.time += 1
                self.f[u] = self.time
                self.topo.insert(0, u)

                self.order.append(u)

        def TopologicalSort(self):
                self.color = ["white"] * len(self.aList)
                self.pi = [None] * len(self.aList)
                self.d = [math.inf] * len(self.aList)
                self.f = [math.inf] * len(self.aList)     
                self.time = 0
                self.topo = []

                self.order = []

                for u in range(len(self.aList)):
                        if self.color[u] == "white":
                                self.DFSVisit(u)

                return self.topo

        def Transpose(self):
                transpose = Graph(range(len(self.aList)), [], True)

                for u in range(len(self.aList)):
                        for v in self.aList[u]:
                                transpose.addEdge(v, u, True)
        
                return transpose

        def SCC(self):
                self.DFS(0)

                transposed = self.Transpose()
                transposed.color = ["white"] * len(transposed.aList)
                transposed.time = 0
                componentList = []
                index = len(self.f) - 1

                while index >= 0:
                    u = self.order[index]
                    if transposed.color[u] == "white":
                        component = []
                        transposed.time += 1
                        transposed.color[u] = "grey"
                        component.append(u)

                        i = 0
                        while i < len(component):
                            v = component[i]
                            i += 1

                            for w in transposed.aList[v]:
                                if transposed.color[w] == "white":
                                    transposed.color[w] = "grey"
                                    component.append(w)
                            
                        for v in component:
                            transposed.color[v] = "black"
                        componentList.append(component)
                    index -= 1

                return componentList"""
    
if __name__ == "__main__":
        dfsTimeIt = """V = [0,1,2,3,4,5,6,7]
E = [(0,1), (1,3), (1,5), (3,4), (4,1), (4,2), (5,3), (6,2), (6,7), (7,3), (7,4), (7,6)]
g = Graph(V,E, True)
color, d, pi, f = g.DFS(0)"""
    
        topologicalSortTimeIt = """V = [0,1,2,3,4,5,6,7]
E = [(0,1), (1,3), (1,5), (3,4), (4,1), (4,2), (5,3), (6,2), (6,7), (7,3), (7,4), (7,6)]
g = Graph(V, E, True)
topo = g.TopologicalSort()"""

        sccTimeIt = """V = [0,1,2,3,4,5,6,7]
E = [(0,1), (1,3), (1,5), (3,4), (4,1), (4,2), (5,3), (6,2), (6,7), (7,3), (7,4), (7,6)]
g = Graph(V,E, True)
SCC = g.SCC()"""

print("DFS method: ", timeit.timeit(setup = setUp, stmt = dfsTimeIt, number=1000000))
print("Topological Sort method: ", timeit.timeit(setup = setUp, stmt = topologicalSortTimeIt, number=1000000))
print("SCC method: ", timeit.timeit(setup = setUp, stmt = sccTimeIt, number=1000000))

