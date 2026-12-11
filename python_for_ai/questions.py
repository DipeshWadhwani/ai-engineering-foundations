# There is an array of  integers. There are also  disjoint sets,  and , each containing  integers. You like all the integers in set  and dislike all the integers in set . Your initial happiness is . For each  integer in the array, if , you add  to your happiness. If , you add  to your happiness. Otherwise, your happiness does not change. Output your final happiness at the end.
#Note: Since  and  are sets, they have no repeated elements. However, the array might contain duplicate elements.
#Input Format

#The first line contains integers  and  separated by a space.
#The second line contains  integers, the elements of the array.
#The third and fourth lines contain  integers,  and , respectively.

n,m = map(int,input().split())
arr = list(map(int,input().split()))
A = set(map(int,input().split()))
B = set(map(int,input().split()))

happiness=0

for num in arr:
    if num in A:
        happiness += 1
    elif num in B:
        happiness -= 1
        
print(happiness)


# Apply your knowledge of the .add() operation to help your friend Rupal.
#Rupal has a huge collection of country stamps. She decided to count the total number of distinct country stamps in her collection. She asked for your help. You pick the stamps one by one from a stack of  country stamps.
#Find the total number of distinct country stamps.
#Input Format
#The first line contains an integer , the total number of country stamps.
#The next  lines contains the name of the country where the stamp is from.

n = int(input())
stamps = set()
for _ in range(n):
    country = input().strip()
    stamps.add(country)
    
print(len(stamps))