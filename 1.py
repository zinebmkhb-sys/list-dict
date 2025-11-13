# #methode1
list= [4, -1,7, -3, 0, 5]
som=sum(x for x in list if x>0)
print(som)
#methodeé
list= [4, -1,7, -3, 0, 5]
som=0
for x in list:
   if x>0:
       som=som+x
print(som)        
