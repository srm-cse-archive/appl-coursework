



def isprime(a):
    '''Checks if the number is prime or not
    Returns True is number is prime False if not prime'''
    import math
    flag=True
    for i in range(2,int(math.sqrt(a))+1):
        if a%i==0:
            flag= False
            break
    return flag

def first_primes(x):
    '''Gives the first x prime numbers'''
    l=[]
    n=2
    while(x>0):
        if isprime(n):
            l.append(n)
            x-=1
        n+=1
    return l

def diff_two(l):
    '''Gives the largest two consecutive primes whose difference is two.'''
    l=l[::-1]
    for i in range(len(l)):
        if l[i]-l[i+1]==2:
            return (l[i],l[i+1])
        
