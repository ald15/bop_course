T = [[1,2,3],[4,5,6],[7,8,9],[10,11,12]]
print('\n'.join(' | '.join(map(str, [T[i][j] for i in range(len(T))])) for j in range(len(T[0]))))
