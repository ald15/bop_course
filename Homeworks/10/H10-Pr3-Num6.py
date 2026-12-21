nums = [ 1, 1, 2, 4, 8, 5, 5, 10]
st = []
for i in nums:
  if not st:
    st.append(i)
    continue
  b = st.pop(-1)
  if b == i:
    st.append(2*b)
  else:
    st.append(b)
    st.append(i)
print(st)