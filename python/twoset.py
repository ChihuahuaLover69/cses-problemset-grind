n = int(input())

lista=list(range(n,0,-1))

def show(s1,s2):
	print("YES")
	print(len(s1))
	s1=map(str,s1)
	print(" ".join(s1))

	print(len(s2))
	s2=map(str,s2)
	print(" ".join(s2))

lista1=[]
lista2=[]
flag=True
while lista:
	if flag:
		lista1.append(lista.pop())
		flag=False
	else:
		lista2.append(lista.pop())
		flag=True
		
if n%2==1:

	error=sum(lista1)-sum(lista2)

	if error%2 == 1:
		print("NO")
	else:
		if (error//2)%2==1:
			lista2.append(lista1.pop(error//4))
			show(lista1,lista2)
		else:
			lista2.append(lista1.pop((error//4)-1))
			lista2.append(lista1.pop(0))
			
			if sum(lista2)==sum(lista1):
				show(lista1,lista2)
			else:
				lista1.append(lista2.pop((error//4)-1))
				
				show(lista1,lista2)
else:
	error=sum(lista2)-sum(lista1)

	if error%2 == 1:
		print("NO")
	else:
		if (error//2)%2==0:

			lista1.append(lista2.pop((error//4)-1))
			show(lista1,lista2)
		else:

			lista1.append(lista2.pop((error//2)-1))
			lista2.append(lista1.pop(error//4))
			show(lista1,lista2)
			
	
