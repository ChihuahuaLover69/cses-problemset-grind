n = int(input())


if n>4 or n==1:
	crude= list(range(1,n+1))
	low = crude[:len(crude)//2]
	high=crude[len(crude)//2:]


	res=[]

	h_flag=True

	while high or low:
		if h_flag:
			k=high.pop()
			h_flag=False
		else:
			h_flag=True
			k=low.pop()
		res.append(str(k))
		
	
	print(" ".join(res))
else:
	if n ==4:
		print("2 4 1 3")
	else:
		print("NO SOLUTION")
