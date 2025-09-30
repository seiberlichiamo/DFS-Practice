import math

class Graph:
    
    """Creates an empty adjacency list called aList. This function uses a dictionary. You will be able to access the
        list per vertex by using v.
        V - A list of Vertices
        E - A list of Edges. This list needs to be a list of tuples.
        directed - Controls whehther the graph is a digraph or not"""
    #This is a constructor in python. Not typical.
    def __init__(self, V, E, directed):
        #Creates an empty adjacency list.
        self.aList = []

        #Sets a list of lists of the amount of vertices.
        for v in range(len(V)):
            self.aList.append([])

        #Adds edges to the adjacency list. Self = this specific object/instance. e[0] = left side, e[1] = right
        for e in E:
            self.addEdge(e[0], e[1], directed)

    """Creates an edge. If directed is true, only one direction will be added. If not, both directions will be added
        v1 - The first vertex that makes up the edge
        v2 - The second vertex that makes up the edge
        directed - Controls whehther the graph is a digraph or not"""
    def addEdge(self, v1, v2, directed):
        #If undirected, it adds directed edges both ways. 
        if not directed: 
            self.aList[v1].append(v2)
            self.aList[v2].append(v1)
        #Since it is directed, it adds a directed edge the correct way only.
        else:
            self.aList[v1].append(v2)

    """Prints the Adjacency List."""
    def printGraph(self):
        for v in self.aList:
            print(v)

            
    """Returns the degree of specified vertex.
        v - The vertex you want to get the degree of"""
    def degree(self, v):
        return len(self.aList[v])

    """Runs Breath First Search on the Graph on source s
        s - The source of the BFS
        
        Return:
            color - List that stores the color of each vertex u in V
            d - The distance list from the source s
            pi - The predecessor list"""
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
        return color, d, pi
            
#Main method.
if __name__ == "__main__":
#Four vertices
    V = [0,1,2,3]
#Tuples. Ordered. Edges connecting various nodes.
    E = [(0, 1), (0, 2), (1, 2), (3, 1), (3, 2)]

    g = Graph(V, E, False)
    g.printGraph()
    
    print("\nDegree of vertex 1: ", g.degree(1),"\n")
    
    color, d, pi = g.BFS(0)
    print(color)
    #Distance.
    print(d)
    #Predecessor.
    print(pi)
