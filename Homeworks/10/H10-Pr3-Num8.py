nums = [0,-1,-3,-2,5,6,6,7,4,5,8,3,8]
st = []
N = 3
for n in nums:
  if len(st)+1 <= N:
    st.append(n)
    continue
  m = 0
  double = 0
  for i in range(len(st)):
    double += (st[i] == n)
    if st[i] < st[m]:
      m = i
  if n > st[m] and double == 0:
    st[m] = n
print(st)