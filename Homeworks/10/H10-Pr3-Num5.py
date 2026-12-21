T = [[1,2,3],[4,5,6],[7,8,9],[10,11,12]]
s = [[T[i][j] for i in range(len(T))] for j in range(len(T[0]))]
for graph in s:
    print(' | '.join(map(str,graph)))