n = int(input())

k=1
combos=["0","1"]

while k<n:
	k+=1
	n_combos=[]
	flag=True
	for i in combos:
		if flag:
			n_combos.append(i+"0")
			n_combos.append(i+"1")
			flag=False
		else:
			n_combos.append(i+"1")
			n_combos.append(i+"0")
			flag=True
			
	n_combos,combos=combos,n_combos
	
print("\n".join(combos))
