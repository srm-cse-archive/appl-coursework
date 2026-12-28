import os

os.chdir('C:\\users\\adithya dutt k\\desktop\\iit')



from types import NoneType

import math

def isprime(a):
    flag=True
    for i in range(2,int(math.sqrt(a))+1):
        if a%i==0:
            flag= False
            break
    return flag

def primes_till(m):
    l=[]
    for i in range(2,m+1):
        if isprime(i):
            l.append(i)
    return l

def prime_product(m):
    if m<2:
        return False
    l= primes_till(m)
    for i in l:
        for j in l:
            if i*j == m:
                return True
    return False


import time
def add(n):
    x=time.time()
    sum=n*(n+1)//2
    y=time.time()
    t=y-x
    return t,sum

def addition(n):
    x=time.time()
    sum=0
    for i in range(1,n+1):
        sum+=i
    y=time.time()
    t=y-x
    return t,sum

def add2(n):
    x=time.time()
    l=list(range(1,n+1))
    a=sum(l)
    y=time.time()
    t=y-x
    return t,a

print(add2(10000000))
print(addition(10000000))


def sub(l):
    l=[1,2,3,-4,3,2,1,5,-6,7,8,9,10]
    l.sort()
    m=l[-1]-l[0]
    for i in range(len(l)-5):
        if l[i+5]-l[i]<m:
            m=l[i+5]-l[i]
    return m


def prime(a):
    if a<2:
        return False
    for i in range(2,int(a**0.5)+1):
        if a%i==0:
            return False
    return True

def primes_upto(a):
    l=[]
    for i in range (2,a):
        if isprime(i):
            l.append(i)
    return l

def isprime(a):
    if a<2:
        return False
    for i in range(2,int(a**0.5)+1):
        if a%i==0:
            return False
    return True
    
def primes_upto(n):
    l=[]
    for i in range (2,n):
        if isprime(i):
            l.append(i)
    return l


def Goldbach(n):
    l=primes_upto(n)
    gnos=[]
    for i in range(2,n//2+1):
        for j in range(n//2,n-1):
            if i+j==n:
                gnos.append((i,j))
    return gnos


def find_Min_Difference(L,P):
    L.sort()
    min=L[-1]-L[0]
    for i in range(len(L)-P-1):
        if L[i+P-1]-L[i]<min:
            min=L[i+P-1]-L[i]
    return min



def create(n,filename):
    import random
    f=open(filename,'w')
    f.write("Reg.no,CGPA\n")
    l=[]
    while len(l)<n:
        x=random.randint(1,100)
        if x not in l:
            l.append(x)
            y=random.randint(600,1000)
            f.write(f'{str(x)},{str(y)}\n')
    f.close()

def create_txt(filename):
    f=open(filename,'r')
    g=open("data.txt",'w')
    f.readline()
    for i in range(50):
        r,n,b,c=f.readline().strip().split(',')
        g.write(f'data[{str(i)}].reg_no={r};\nstrcpy(data[{str(i)}].name,"{n}");\nstrcpy(data[{str(i)}].branch,"{b}");\ndata[{str(i)}].cgpa={c};\n')
    f.close()
    g.close()
    return 0


def partition(Array, low, up):
    i=low+1
    j=up
    pivot=Array[low]
    while(i<=j):
        while(Array[i]<pivot and i<up):
            i+=1
        while(Array[j]>pivot):
            j-=1
        if(i<j):
            Array[i],Array[j]=Array[j],Array[i]
            i+=1
            j-=1
        else:
            i+1
    Array[low]=Array[j]
    Array[j]=pivot
    return j


def comes_out(s):
    if s[0]==0 or s[-1]==1:
        return False
    k=1
    for i in range(1,len(s)-1):
        if s[i]==1:
            k+=1
        else:
            k-=1
        if k<0:
            return False
    if k>0:
        return False
    return True


def histogram(l):
    d={}
    for x in l:
        if x not in d:
            d[x]=1
        else:
            d[x]+=1
    new_l=[]
    for a in d.keys():
        new_l.append((a,d[a]))
    return new_l

def sorted_list(L):
    sorted_l=[]
    while(len(L)>0):
        n=L[0][0]
        r=L[0][1]
        for x in L:
            if x[1]<r:
                r=x[1]
                n=x[0]
            elif x[1]==r:
                if x[0]<n:
                    n=x[0]
        sorted_l.append((n,r))
        L.remove((n,r))
    return sorted_l

def histogram(l):
    d={}
    for x in l:
        if x not in d:
            d[x]=1
        else:
            d[x]+=1
    new_l=[]
    for a in d.keys():
        new_l.append((a,d[a]))
    return sorted_list(new_l)


def are_parallel(a,b):
    if b[0]!=0 and b[1]!=0:
        if a[0]/b[0]!=a[1]/b[1]:
            return False
        if b[2]!=0:
            if a[0]/b[0]==a[2]/b[2]:
                return False
        if a[2]==0:
            return False
        return True
    if (b[0]==0 and a[0]!=0) or (b[1]==0 and a[1]!=0):
        return False
    if b[0]==0:
        if b[2]!=0:
            if a[1]/b[1]==a[2]/b[2]:
                return False
            return True
        if a[2]==0:
            return False
        return True
    if b[2]!=0:
        if a[0]/b[0]==a[2]/b[2]:
            return False
        return True
    if a[2]==0:
        return False
    return True


def are_parallel_lines(l1, l2):
  if(l1[1]!=0 and l2[1]!=0):
    if(l1[0]/l1[1]==l2[0]/l2[1]):
      return True
    else:
      return False
  else:
    if(l1[0]==l2[0] and l1[1]==l2[1]):
      return True
    else:
      return False


def merge_sort(a):
    if len(a)<2:
        return a
    l=a[:len(a)//2]
    r=a[len(a)//2:]
    merge_sort(l)
    merge_sort(r)
    i=j=k=0
    while i<len(l) and j<len(r):
        if l[i]<r[j]:
            a[k]=l[i]
            i+=1
        else:
            a[k]=r[j]
            j+=1
        k+=1
    while i<len(l):
        a[k]=l[i]
        i+=1
        k+=1
    while j<len(r):
        a[k]=r[j]
        j+=1
        k+=1
    return a


def Find_Min_Difference(L,P):
    L.sort()
    min_d=L[-1]-L[0]
    for i in range(len(L)-P-1):
        if min_d>L[i+P-1]-L[i]:
            min_d=L[i+P-1]-L[i]
    return min_d


def c(o):
    v=int(o[1:])
    return v

def conbinationSort(l):
    d={}
    l1=[]
    l2=[]
    for i in range(len(l)):
        m=list(l[i])
        if m[0] not in d:
            d[m[0]]=[l[i]]
        else:
            d[m[0]]+=[l[i]]
    while d!={}:
        a=min(d)
        k=list(l[a])
        j=sorted(k,reverse=True,key=c)
        l1+=k
        l2+=j
        d.pop(a)
    return l1,l2


def q1(filename):
    import psycopg2
    import os
    import sys
    conn=None
    f=open(filename,'r')
    s=f.readline()
    conn=psycopg2.connect(database=sys.argv[1],user=os.environ.get('PGUSER'),password=os.environ.get('PGPASSWORD'),host=os.environ.get('PGHOST'),port=os.environ.get('PGPORT'))
    curr=conn.cursor()
    curr.execute("select a.name from referees a, match_referees b, matches c where a.referee_id=b.referee and b.match_num=c.match_num and c.match_date=%s",(s,))
    while True:
        row=curr.fetchone()
        if not row:
            break
        l=[]
        l+=row[0].split()
        x=l[-1]
        for i in range(len(l)-1):
            x+=' '+l[i][0]
        print(x)
    curr.close()
    conn.close()
    return


def q2(filename):
    import psycopg2
    import os
    import sys
    import math
    conn=None
    f=open(filename,'r')
    s=f.readline()
    conn=psycopg2.connect(database=sys.argv[1],user=os.environ.get('PGUSER'),password=os.environ.get('PGPASSWORD'),host=os.environ.ghet('PGHOST'),ports=os.environ.get('PGPORTS'))
    curr=conn.cursor()
    curr.execute("select sum(a.host_team_score) from matches a,teams b where a.host_team_score>a.guest_team_score and a.host_team_id=b.team_id and name like '{}%'".format(s))
    row=curr.fetchone()
    s=int(row[0])
    x=s*10
    p=math.pi
    x_deg=x*p/180
    ans=round(math.cos(x_deg),2)
    print(ans)
    curr.close()
    conn.close()
    return


def DishPrepareOrder(order_list):
    d={}
    for x in order_list:
        if x not in d:
            d[x]=1
        else:
            d[x]+=1
    new_d={}
    for x in d.keys():
        if d[x] not in new_d:
            new_d[d[x]]=[x]
        else:
            new_d[d[x]]+=[x]
    l=[]
    while new_d !={}:
        m=max(new_d)
        x=new_d[m]
        while x!=[]:
            a=min(x)
            l.append(a)
            x.remove(a)
        new_d.pop(max(new_d))
    return l


def findConnectionLevel(n,Gmat,Px,Py):
    a_l={}
    for i in range(n):
        a_l[i]=[]
        for j in range(n):
            if Gmat[i][j]==1:
                a_l[i].append(j)
    level={}
    for i in range(n):
        level[i]=-1
    l=[]
    l.append(Px)
    level[Px]=0
    while l!=[]:
        a=l[0]
        l=l[1:]
        for i in a_l[a]:
            if level[i]==-1:
                level[i]=1+level[a]
                l.append(i)
    if level[Py]==-1:
        return 0
    return level[Py]


def mergeKLists(L):
    new_l=[]
    for x in L:
        for i in x:
            new_l.append(i)
    return sorted(new_l)


def findOcc(L,x):
    return L.index(x),L[::-1].index(x)


def binary_search_recursive(l,k):
    mid=len(l)//2
    if l==[]:
        return False
    if l[mid]==k:
        return True
    if l[mid]>k:
        return binary_search_recursive[:mid],k)
    if l[mid]<k:
        return binary_search_recursive[mid+1:],k)
    return False


import os
import sys 
import psycopg2

def isprime(a):
    flag=True
    for i in range(2,int((a**(1/2))+1)):
        if a%i==0:
            flag= False
            break
    return flag

conn=None
conn=psycopg2.connect(database=sys.argv[1],user=os.environ.get('PGUSER'),password=os.environ.get('PGPASSWORD'),host=os.environ.get('PGHOST'),port=os.environ.get('PGPORT'))
curr=conn.cursor()
curr.execute("select a.name, b.name, a.jersey_no from players a, teams b where a.team_id=b.team_id order by a.name desc,b.name desc")
l=[]
while True:
    row=curr.fetchone()
    if not row:
        break
    x=int(row[2])
    if isprime(x):
        l.append((row[0],row[1]))
for i in l:
    print(f'{i[0]}, {i[1]}')
curr.close()
conn.close()




def lastletters(word):
    return word[-1]+' '+word[-2]


def is_power_of_two(n):
    if n==0:
        return False
    while n!=1:
            if n%2!=0:
                return False
            n=n//2        
    return True


def isPower(arr):
    new_arr=[]
    for i in arr:
        if is_power_of_two(i):
            new_arr.append(1)
        else:
            new_arr.append(0)
    return new_arr

def fourthBit(number):
    return int(bin(number)[-4])



def do_it():
    from sketchpy import library as lib
    obj=lib.rdj()
    obj.draw()


def asignment2():
    #Program to plot a histogram from the values of the given list.

    from matplotlib import pyplot as plt

    x=[60,25,70]
    y=[60,25,70]
    plt.hist(x,bins=10)
    plt.show()



def tkcnava():
    from tkinter import * 
    top = Tk() 
    top.geometry("200x200") 
    #creating a simple canvas 
    c = Canvas(top,bg =
    "pink",height = "200") 
    c.pack() 
    top.mainloop()

import time
def ins(l):
    t1=time.time()
    l.count(-1)
    t2=time.time()
    return t2-t1


