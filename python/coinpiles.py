n=int(input())
lista=[]
for i in range(n):
	a,b=map(int,input().split())
	lista.append([a,b])


	if (a + b) % 3 == 0 and a <= 2*b and b <= 2*a:

		print("YES")
			
	else:
		print("NO")
