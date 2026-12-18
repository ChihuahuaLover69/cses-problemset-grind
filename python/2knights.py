n=int(input())

k=2
contados=0
print(0)
#print(contados)
while k<=n:
	nuevos=2*k -1

	contados+=((nuevos)*(k**2))#-(1+((k-1)**2))
	contados-=int(((nuevos+1)/2)*nuevos)
	if k==3:
		contados-=(nuevos*2)-2
	elif k>3:

		contados-=(4)+(4*3)+max(nuevos-7,0)*4
	print(contados)
	k+=1
	
