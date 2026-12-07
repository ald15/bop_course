raw_scores = [[1,2,3,0],[2,3,0,6],[4,2,6,2]]
scores = [list(map(int,i)) for i in raw_scores]
print(scores)
for j in raw_scores:
  for h in range(len(j)):
    if j[h] != 0:
      j[h] += 1
print(raw_scores)
print(raw_scores[1][:2])