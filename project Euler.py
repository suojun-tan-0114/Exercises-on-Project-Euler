#project Euler
# s=0
# for i in range(1,1000):
#     if i%3==0 or i%5==0:
#         s=s+i

# print(s)


# problem 2

# s=1 
# l=2
# temp=None
# sum=0
# while s<4000000:
#    if s%2 ==0: 
#         sum=sum+s

#    temp=l
#    l=s+l
#    s=temp

# print(sum)


# # problem 6

# s=range(1,101)
# number_1= sum(s)**2
# i=1
# x=0
# while i<=100:
#     x=x+(i**2)
#     i=i+1

# total=number_1-x
# print(total)


# fhand = open('mbox.txt')
# print(fhand)


# count = 0
# for line in fhand:
#     count = count + 1
# print('Line Count:', count)

# fhand = open('mbox-short.txt')
# inp = fhand.read()
# print(len(inp))
# print(inp[:20])
# fhand = open('mbox-short.txt')
# for line in fhand:
#     if line.startswith('From:'):
#         print(line)

# fhand = open('mbox-short.txt')
# for line in fhand:
#     line = line.rstrip()
#     if line.startswith('From:'):
#         print(line)

# fhand = open('mbox-short.txt')
# for line in fhand:
#     line = line.rstrip()
# # Skip 'uninteresting lines'
#     if line.startswith('From:'):
#         continue
# # Process our 'interesting' line
#     print(line)


# fhand = open('mbox-short.txt')
# for line in fhand:
#     line = line.rstrip()
#     if line.find('@uct.ac.za') == -1: continue
#     print(line)

# count=20
# x=[*range(11,21)]
# print(x)
# t=0
# while t<10:
#     t=0
#     for i in x:
#         if count % i == 0:
#             t=t+1
            
#     print(count)
#     count=count+20

# print('correct', count)


#5
# d=[2,3,5,7,11,13,17,19]
# x=1
# for i in d:
#     p=1
#     while i**p <= 20:
#         p=p+1
#     x=x*(i**(p-1))    
# print(x)



    
#3
# x=600851475143
# i=3
# while i <= x:
#     p=0
#     while x%(i**(p+1)) ==0:
#         p=p+1
#     x=x/(i**p)
#     i=i+1
# print(i-1)

#4
# x=998
# while x>=100:
#     y=x*1000+(x%10)*100+(x//10-(x//100)*10)*10+(x//100)
#     number=y
#     i=2
#     while i <= number:
#         while number%i ==0:
#             number=number/i
#         i=i+1
#     maxp=i-1
#     if maxp<=1000:
#         print(maxp)
#         break
#     else:
#         x=x-1


# print(y)
# print(number)



# x=998
# t=True
# while (x>=100) and t:
#     number=x*1000+(x%10)*100+(x//10-(x//100)*10)*10+(x//100)
#     d=999
#     while d>=100:
#         if number%d==0 and number/d<1000:
#             print(number)
#             t=False
#             break
#         else:
#             d=d-1
#     x=x-1
# print(number)

#7
# L=[2]
# x=3
# while len(L)<10001:
#     t=True
#     for i in L:
#         if x%i==0:
#             t=False
#             break
#     if t:
#         L.append(x)
#     x=x+2
# print(L[-1])

# a=1
# t=True
# while t:
#     for b in [*range(a+1,667)]:
#         c=1000-b-a
#         if a**2+b**2==c**2:
#             m=a*b*c
#             t=False
#             break
#     a=a+1
# print(m)    

# x=7316717653133062491922511967442657474235534919493496983520312774506326239578318016984801869478851843858615607891129494954595017379583319528532088055111254069874715852386305071569329096329522744304355766896648950445244523161731856403098711121722383113622298934233803081353362766142828064444866452387493035890729629049156044077239071381051585930796086670172427121883998797908792274921901699720888093776657273330010533678812202354218097512545405947522435258490771167055601360483958644670632441572215539753697817977846174064955149290862569321978468622482839722413756570560574902614079729686524145351004748216637048440319989000889524345065854122758866688116427171479924442928230863465674813919123162824586178664583591245665294765456828489128831426076900422421902267105562632111110937054421750694165896040807198403850962455444362981230987879927244284909188845801561660979191338754992005240636899125607176060588611646710940507754100225698315520005593572972571636269561882670428252483600823257530420752963450
# x=str(x)
# i=0 
# max=0
# while i<=len(x)-13:
#     m=1
#     for j in range(13):
#         m=m*int(x[i+j])
#     if m>max:
#         max=m
#     i=i+1
# print(max)

# sum=2
# for x in [*range(3,2000000)]:
#     f=1
#     for j in [*range(1,x)]:
#         f=f*j
#     if ((f+1)%x)==0:
#         print(x)
#         sum=sum+x
# print(sum)

# import math
# p=[2]
# sum=2
# for x in [*range(3,2000000)]:
#     t=True
#     j=math.sqrt(x)
#     i=0
#     while p[i]<=j:
#         if x%p[i]==0:
#             t=False
#             break
#         i=i+1
#     if t:
#         p.append(x)
#         print(x)
#         sum=sum+x
# print(sum)

# x=2**1000
# x=str(x)
# sum=0
# for i in range(len(x)):
#     sum=sum+int(x[i])
# print(sum)

# p=1
# for i in [*range(1,101)]:
#     p=p*i
# x=str(p)
# sum=0
# for i in range(len(x)):
#     sum=sum+int(x[i])
# print(sum)

# x=open("13.txt")
# print(x)
# sum=0
# for i in x:
#     sum=sum+int(i)
# sum=str(sum)
# print(sum[0:10])

#11
# x=open("11.txt")
# L=[]
# n=0
# for i in x:
#     s=str(i)
#     temp=s.split()
#     L.append(temp)
#     n=n+1
#     print(L)
# max=0
# #columns
# print('columns')
# for i in range(20):
#     for j in range(17):
#         c=int(L[j][i])*int(L[j+1][i])*int(L[j+2][i])*int(L[j+3][i])
#         if c> max:
#             max=c
#             print(max)
# #rows
# print('end of columns')
# for j in range(20):
#     for i in range(17):
#         c=int(L[j][i])*int(L[j][i+1])*int(L[j][i+2])*int(L[j][i+3])
#         if c> max:
#             max=c
# #diagonals
# for j in range(17):
#     for i in range(17):
#         c=int(L[j][i])*int(L[j+1][i+1])*int(L[j+2][i+2])*int(L[j+3][i+3])
#         if c> max:
#             max=c

# for j in range(17):
#     for i in [*range(3,20)]:
#         c=int(L[j][i])*int(L[j+1][i-1])*int(L[j+2][i-2])*int(L[j+3][i-3])
#         if c> max:
#             max=c

# print(max)


# def length(n):
#     l=1
#     while n!=1:
#         if n%2:
#             n=n/2
#         else: 
#             n=3*n+1
#         l=l+1
#     return l
# print(length(1000))

# y=2
# L=[1]
# while y<1000000:
#     l=1
#     x=y
#     while x!=1 and x>=y:
#         if x%2==0:
#             x=x/2
#         else: 
#             x=3*x+1
#         l=l+1
#     if x==1:
#         L.append(l)
#     if x>1:
#         L.append(l+L[int(x)-1]-1)
#     y=y+1

# max=max(L)
# print(max)
# p=0
# for i in range(999999):
#     if L[i]==max:
#        print(i+1)
    
# count=1
# x=1
# d=0
# while d<=500:
#     d=0
#     y=x
#     while y>=1:
#         if x%y==0:
#             d=d+1
#         y=y-1
#     print(x)
#     x=x+count+1
#     count=count+1

# print(x)

# l=[1, 2, 3]
# t=[j+1 for j in l]
# print(t)


# import math
# L=[]
# c=20
# x=32
# y=528
# z=y
# while c<=500:
#     L=[]
#     x=x+1
#     y=z+x
#     z=y
#     p=2
#     while p<=y:
#         i=0
#         while y%(p**(i+1)) ==0:
#             i=i+1
#         y=y/(p**i)
#         L.append(i+1)
#         p=p+1
#     c=math.prod(L)
#     print(c)
#     print(z)
# print(z)

# #15
# n=1
# m=1
# y=1
# z=1
# while n<=40:
#     y=y*n
#     n=n+1
# while m<=20:
#     z=z*m
#     m=m+1
# print(y/(z**2))

# #25
# i=3
# e=1
# f=2
# while len(str(f))<1000:
#     e1=f
#     f=e+f
#     e=e1
#     i=i+1
# print(i)

# #48
# i=1
# sum=1
# while i<=999:
#     i=i+1
#     sum=sum+i**i
#     sum=sum%10000000000
# print(sum)


# sum1to9=3+3+5+4+4+3+5+5+4
# sum11to19=6+6+8+8+7+7+9+8+8
# sum1to99=sum1to9*9+3+sum11to19+6*10+6*10+5*10+5*10+5*10+7*10+6*10+6*10
# sum1to1000=sum1to99*10+7*900+3*891+(sum1to9)*100+3+8
# print(sum1to1000)

# #28
# i=1
# l=1
# sum=1
# while i<=1000:
#     i=i+2
#     for j in [1,2,3,4]:
#         l=l+i-1
#         sum=sum+l
# print(sum)

# Y=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
# L=[]
# y=0
# i=9
# x=1000000
# while i>=0:
#     y=1
#     f=1
#     for j in range(i):
#         f=f*(j+1)
#     while (x-y*f)>0:
#         y=y+1 
#     L.append(Y[y-1])
#     Y.pop(y-1)
#     x=x-(y-1)*f
#     i=i-1
#     print(L)
#     print(Y)  
#     print('x',x)
#     print('y', y)
#     print('loop end')
    
# delimiter=''
# print(x)
# print(delimiter.join(map(str, L)))


# L=[]
# for i in range(10):
#     L.append(i^5)

# L=[]

# for i in range(354295):
#     n=str(i)
#     sum1=0
#     for j in range(len(n)):
#         sum1=sum1+int(n[j])**5
#     if sum1==i:
#         L.append(i)
# S=sum(L)
# print(L)
# print(S)


# d=[2,3,5,7,11,13,17,19,23, 29,31,37,41, 43, 47, 53,59,61, 67,71, 73, 79, 83, 89,97]
# M=[]
# N=[]
# len(d)
# L=[]
# for x in d[2:-1]:
#     for e in range(2,101):
#         L.append(x**e)

# for i in range(len(d)):
#     for j in range(i,len(d)):
#         if d[i]*d[j]<=100:
#             for e in range(2,101):
#                 L.append((d[i]*d[j])**e)
# for e in range(51,101):
#     L.append(36**e)
#     L.append(25**e)
#     L.append(49**e)

# n=1
# while 2**n<100:
#     for e in range(2,101):
#         t=True
#         for f in M:
#             if (2**n)**e==f:
#                 t=False
#                 break
#         if t:
#             M.append((2**n)**e)
#     n=n+1

# print(len(M))
# n=1
# while 3**n<100:
#     for e in range(2,101):
#         t=True
#         for f in N:
#             if (3**n)**e==f:
#                 t=False
#                 break
#         if t:
#             N.append((3**n)**e)
#     n=n+1

# print(len(N))




# for i in range(8):
#     for j in range(i,8):
#         for k in range(j,8):
#             if d[i]*d[j]*d[k]<=100:
#                 for e in range(2,101):
#                     L.append((d[i]*d[j]*d[k])**e)            
# print(len(L))
# print(len(L)+len(N)+len(M))

# L=[]
# for n in range(2,101):
#     for e in range(2,101):
#         t=True
#         for f in L:
#             if (n)**e==f:
#                 t=False
#                 break
#         if t:
#             L.append((n)**e)
# print(len(L))

# n=11
# sum=0
# while n<=2540200:
#     s=str(n)
#     t=0
#     for i in range(1,len(s)+1):
#         f=1
#         for j in range(1,int(s[i-1])+1):
#             f=f*j
#         t=t+f
#     if t==n:
#         sum=sum+n

#     n=n+1
# print(sum)


# x=1
# sum=0
# while x<=1000000:
#     s=str(x)
#     t=True
#     m=True
#     if len(s)%2==0:
#         for i in range(1, int(len(s)/2+1)):
#             if int(s[i-1])!= int(s[-i]):
#                 t=False
#     else: 
#          for i in range(1, int((len(s)-1)/2+1)):
#             if int(s[i-1])!= int(s[-i]):
#                 t=False
#     if t:
#         b=bin(x)[2:]
#         if len(b)%2==0:
#             for i in range(1, int(len(b)/2+1)):
#                 if int(b[i-1])!= int(b[-i]):
#                     m=False
#         else: 
#             for i in range(1, int((len(b)-1)/2+1)):
#                 if int(b[i-1])!= int(b[-i]):
#                     m=False
#         if m and t:
#             sum=sum+x
#     x=x+1
# print(sum)

#23
# a=13
# L=[12,]
# while a<= 28123:
#     s=0
#     for d in range(1,int(a/2)+1):
#         if a%d==0:
#             s=s+d
#     if s>a:
#         L.append(a)
#         # print(L)
#     a=a+1
# S=[]
# print(L)
# for i in range(len(L)):
#     for j in range(i+1):
#         s=L[i]+L[j]
#         if s<=28123:
#             S.append(s) 
# ss=0
# S=list(set(S))
# print(S)
# for s in S:
#     ss=ss+s
# f=(28123*(1+28123))/2-ss
# print(f)


#35
# import math
# C=[2,3,5,7,11,13,17,31,37,71,73,79,97]
# p=101
# while p<=1000000:
#     sp=str(p)
#     c=True
#     for i in range(len(sp)):
#         if int(sp[i])%2==0:
#             c=False
#             break
#     if c:
#         b=True
#         for d in range(2,int(math.sqrt(p))+1):
#             if p%d==0:
#                 b=False
#                 break
#         if b:
#             e=True
#             for i in range(len(sp)):
#                 if e:
#                     n=sp[i:len(sp)]+sp[0:i]
#                     n=int(n)
#                     for d in range(2,int(math.sqrt(n))+1):
#                         if n%d==0:
#                             e=False
#                             break
#             if e:
#                 C.append(p)
#     p=p+2
# print(len(C))

#40
# s=str(12345678910)
# n=11
# while n<=1000000:
#     if len(s)<1000000:
#         s=s+str(n)
#     n=n+1
# pr=int(s[0])*int(s[9])*int(s[100-1])*int(s[1000-1])*int(s[10000-1])*int(s[100000-1])*int(s[1000000-1])
# print(pr)

#27
# import math
# c=0
# amax=-999
# bmax=2
# for a in range(-999,1000):
#     for b in range(2,998):
#         e=True
#         for d in range(2,int(math.sqrt(b))+1):
#             if b%d==0:
#                 e=False
#                 break
#         if e:
#             n=1
#             f=True
#             while f:
#                 x=n**2+a*n+b
#                 if x>0:
#                     for d in range(2,int(math.sqrt(abs(x)))+1):
#                         if x%d==0:
#                             f=False
#                             break
#                 else:
#                     f=False

#                 n=n+1
#             if n>c:
#                 c=n
#                 amax=a
#                 bmax=b
#                 print(c)
# print(amax* bmax)

#42
# worth = {
#     'A':1, 'B':2, 'C':3, 'D':4, 'E':5, 'F':6, 'G':7,
#     'H':8, 'I':9, 'J':10, 'K':11, 'L':12, 'M':13, 'N':14,
#     'O':15, 'P':16,'Q':17, 'R':18, 'S':19, 'T':20, 'U':21, 
#     'V':22, 'W':23, 'X':24, 'Y':25, 'Z':26}

# def findworth(word):
#     total = 0
#     for char in word:
#         if char in worth:
#             total += worth[char]
#     return total
# x=open("0042_words.txt")
# inp=x.read()
# delimiter=','
# y=inp.split('","')
# y[0]='A'
# y[-1]='YOUTH'
# L=[]
# for i in range(1,50):
#     L.append(int(i*(i+1)/2))
# print(L)
# c=0
# for w in y:
#     number=findworth(w)
#     print(number)
#     if number in L:
#         c=c+1

# print(c)


#45
# T=[]
# P=[]
# H=[]

# for i in range(1,100001):
#     T.append(int(i*(i+1)/2))
#     P.append(int(i*(3*i-1)/2))
#     H.append(int(i*(2*i-1)))
# for i in range(144,100000):
#     print(i)
#     for j in range(i, 100000):
#         if (H[i] ==P[j]):
#             if (H[i]== T[j]):
#                 print(H[i])
#                 break

T=[]
P=[]
H=[]
C=[]

for i in range(1,100001):
    T.append(int(i*(i+1)/2))
    P.append(int(i*(3*i-1)/2))
    H.append(int(i*(2*i-1)))
for i in range(144,100000):
    print(i)
    if (H[i] in P):
        C.append(i)
    
for j in C:
    if (H[j] in T):
            print(H[j])
            break








    







                    



    






    















 






     