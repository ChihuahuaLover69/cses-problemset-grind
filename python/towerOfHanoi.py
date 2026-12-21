n=int(input())
k = 2**(n) - 1
print(k)

def towerOfHanoi(n, from_, to, aux):
    

    if n >= 1:
        towerOfHanoi(n - 1, from_, aux, to)

        # Move the largest disk to the target rod
        print(from_,to)


        towerOfHanoi(n - 1, aux, to, from_)
        

if __name__ == "__main__":

    towerOfHanoi(n, 1, 3, 2)
#ILOVEYOUGEEKSFORGEEKS
