"""Method to retrieve words from the user to be used in sequence alignment
                Return: the entered words"""
def getWords():
        word1 = input("Enter a word: ")
        word2 = input("Enter a second word: ")

        print("You entered", word1, "and", word2)

        return word1, word2

"""Calculates the value for a (mismatch cost)
        Return- the cost for a mismatch based on whether letters are equivalent or not"""
def aCalculation(x, y):
        if x == y:
                return 0
        else:
                return 2

"""Method to perform sequence alignment on the retrieved words
        -word1 is the first word
        -word2 is the second word
        -a is the mismatch cost
        -d is the gap cost

        Return: cost for sequence alignment"""
def sequenceAlignment(word1, word2, a, d):
        """Initialize length of words"""
        m = len(word1)
        n = len(word2)

        """Create table for sequence alignment with default values 0"""
        A = [[0] * (n + 1) for _ in range(m  + 1)]

        """Create values for first row"""
        for i in range(1, m + 1):
                A[i][0] = i * d
        """Create values for first column"""
        for j in range(1, n + 1):
                A[0][j] = j * d

        """Build table based on words inputted"""
        for j in range(1, n + 1):
                for i in range(1, m + 1):
                        matchingCost = a(word1[i - 1], word2[j - 1]) + A[i - 1][j - 1]
                        word2GapCost = d + A[i - 1][j]
                        word1GapCost = d + A[i][j - 1]
                        A[i][j] = min(matchingCost, word2GapCost, word1GapCost)
                
        """returns cost"""
        return  A[m][n]


if __name__ == "__main__":
        word1, word2 = getWords()
        cost = sequenceAlignment(word1, word2, aCalculation, 2)
        print("Sequence Alignment minimum cost:", cost)

        
