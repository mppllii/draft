A = input()
B = input()
res = []
for i in range(len(B)-len(A)+1):
    if B[i:len(A)+i] == A:
        res.append(i)
if res == []:
    print(-1)
else:
    print(' '.join(map(str,res)))