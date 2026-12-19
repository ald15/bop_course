# Найти все интервалы и вывести их в сортированном виде

nums = [1,1,2,2,2,3,3,3,4,4,4,5,5]
st = []
ma = [0,0]
for i in range(len(nums)):
  if not st:
    st.append([i,1])
    continue
  if nums[st[-1][0]] == nums[i]:
    st[-1][1] += 1
  else:
    b = st.pop()
    if b[1] > ma[1]:
      ma = b
    st.append(b)
    st.append([i,1])
print(st)
def f(x):
  return x[1]
print(sorted(st, key = f))