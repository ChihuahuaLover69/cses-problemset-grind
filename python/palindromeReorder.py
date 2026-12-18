texto=str(input())

dic={}

for i in texto:
	dic[i]=dic.get(i,0)+1

last=""
res=""
first_even=False
for l,c in dic.items():
	if not c%2==0:
		if not first_even:
			first_even=True
			last=l
		else:
			dic={}
			print("NO SOLUTION")
			break
	else:
		res_1=res[:len(res)//2]
		res_2=res[len(res)//2:]
		res=res_1+(l*c)+res_2

			

if dic:

		
	if first_even:
		res_1=res[:len(res)//2]
		res_2=res[len(res)//2:]
		res=res_1+(last*dic.get(last))+res_2
		

	print(res)
