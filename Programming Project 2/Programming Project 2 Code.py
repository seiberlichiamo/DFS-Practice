import math

class Graph:
    
    """Creates an empty adjacency list called aList. This function uses a dictionary. You will be able to access the
        list per vertex by using v.
        V - A list of Vertices
        E - A list of Edges. This list needs to be a list of tuples.
        directed - Controls whehther the graph is a digraph or not"""
    def __init__(self, V, E, directed):
        self.aList = []
        
        for v in range(len(V)):
            self.aList.append([])
            
        for e in E:
            self.addEdge(e[0], e[1], directed)

    """Creates an edge. If directed is true, only one direction will be added. If not, both directions will be added
        v1 - The first vertex that makes up the edge
        v2 - The second vertex that makes up the edge
        directed - Controls whehther the graph is a digraph or not"""
    def addEdge(self, v1, v2, directed):
        if not directed: 
            self.aList[v1].append(v2)
            self.aList[v2].append(v1)
        else:
            self.aList[v1].append(v2)

    """Prints the Adjacency List."""
    def printGraph(self):
        count = 0
        for v in self.aList:
            print(count, ": ", v)
            count =  count + 1

            
    """Returns the degree of specified vertex.
        v - The vertex you want to get the degree of
        Return:
            len(self.aList[v]) - The number of edges coming out of the vertex."""
    def degree(self, v):
        return len(self.aList[v])

    """Runs Depth First Search on the Graph starting at source s
        s - the source vertex for DFS

        Return:
            color - a list that stores the color of each vertex u in V
            d - the distance list from source s
            pi - the predecessor list"""
    def DFS(self, s):
        """sets parameters for every vertex before the search"""
        self.color = ["white"] * len(self.aList)
        self.d = [math.inf] * len(self.aList)     
        self.f = [math.inf] * len(self.aList)     
        self.pi = [None] * len(self.aList)
        self.topo = [None] * len(self.aList)

        """establishes a base time"""
        self.time = 0
        
        """New list for SCC; determines the order of vertices by end time when determining how DFS runs"""
        self.order = []

        """Performs DFS from the source first"""
        self.DFSVisit(s)

        """DFS"""
        for u in range(len(self.aList)):
            if self.color[u] == "white":
                self.DFSVisit(u)

        return self.color, self.d, self.pi, self.f

    """DFSVisit performs the main functionality of DFS, searching through vertices to find connecting vertices
    u = the vertex to begin searching at"""
    def DFSVisit(self, u):
        """Sets new parameters for the found white vertex"""
        self.time += 1
        self.d[u] = self.time
        self.color[u] = "grey"

        """Recursive call of DFS, following its flow of moving down levels constantly when able"""
        for v in self.aList[u]:
            if self.color[v] == "white":
                self.pi[v] = u
                self.DFSVisit(v)
                
        """When DFS can no longer be called on a grey vertex, it completes"""
        self.color[u] = "black"
        self.time += 1
        self.f[u] = self.time
        self.topo.insert(0, u)

        """Adds the completed vertex to the order list for SCC"""
        self.order.append(u)

    """TopologicalSort runs topological sort to give the order of the vertices by their end time
    Return:
        self.topo is the list of vertices in order of their ending runtime"""
    def TopologicalSort(self):
        self.color = ["white"] * len(self.aList)
        self.pi = [None] * len(self.aList)
        self.d = [math.inf] * len(self.aList)
        self.f = [math.inf] * len(self.aList)
        self.time = 0
        self.topo = []
        self.order = []

        """Performs DFS on the graph, which makes the topological list"""
        for u in range(len(self.aList)):
            if self.color[u] == "white":
                self.DFSVisit(u)

        """return the topological list"""
        return self.topo

    """Transpose creates a graph with the inverse directional edges compared to the original graph
    Return:
        transpose is the transposed graph with directed edges pointing opposite ways to the original"""
    def Transpose(self):
        """Create a new directed Graph object with the same vertices as the original but no edges"""
        transpose = Graph(range(len(self.aList)), [], True)

        """Loops through the adjacency list of each vertex, creating opposite edges to the original graph"""
        for u in range(len(self.aList)):
            for v in self.aList[u]:
                transpose.addEdge(v, u, True)
        
        return transpose

    """SCC finds strongly connected components for a Graph using DFS, transpose, and a second version
        of DFS working with the results from Transpose
        Return:
            componentList is the list of components after the entire procedure is completed"""
    def SCC(self):
        """Initial DFS"""
        self.DFS(0)

        """Create transposed Graph"""
        transposed = self.Transpose()
        transposed.color = ["white"] * len(transposed.aList)
        transposed.time = 0
        componentList = []
        """Establish an index based on finish time"""
        index = len(self.f) - 1

        while index >= 0:
            u = self.order[index]
            """Create new components for each new white vertex"""
            if transposed.color[u] == "white":
                component = []
                transposed.time += 1
                transposed.color[u] = "grey"
                component.append(u)

                """Starts an exploration of all vertices in the current component"""
                i = 0
                while i < len(component):
                    v = component[i]
                    i += 1

                    """Explores all vertices connected to the source of the component"""
                    for w in transposed.aList[v]:
                        if transposed.color[w] == "white":
                            transposed.color[w] = "grey"
                            component.append(w)
                            
                """Begins to mark all vertices in the current component as fully explored"""
                for v in component:
                    transposed.color[v] = "black"
                componentList.append(component)
            index -= 1

        """Returns the final list of separate components"""
        return componentList
    
if __name__ == "__main__":
    V = [0,1,2,3,4]
    E = [(0,1), (1,3), (3,4), (4,1), (4,2)]

    g = Graph(V,E, True)
    g.printGraph()

    color, d, pi, f = g.DFS(0)
    print(color)
    print(d)
    print(pi)
    print(f)

    topo = g.TopologicalSort()
    print("Topological Order:", topo)

    transpose = g.Transpose()
    print("Transposed Graph:")
    transpose.printGraph()

    SCC = g.SCC()
    print("Strongly Connected Components:", SCC)
