nums = [1,1,2,2,2,3,3,3,4,4,4,5,5]
st = []
lenc = 1
max_len = 0
raw = []
for i in nums:
  if not st:
    st.append(i)
    continue
  b = st.pop(-1)
  if b == i:
    #print(b, i, "они равны")
    st.append(b)
    st.append(i)
    #print(st)
    lenc += 1
  else:
    #print(b, i,"они не равны")
    st.clear()
    st.append(i)
    lenc = 1
  print(st)
  print(lenc)
print(st)
print(raw)

#Пока еще думаю