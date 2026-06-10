import numpy as np

a1=np.array([1,2,3]) #Arreglo unidimensional
print("a=",a1) 
print(type(a1)) #Mostramos tipo del objeto
print("")

a2=np.array([[1,2],[3,4]]) #Arreglo bidimensional formato ([[renglón1],[renglón2]]) 
print(a2)
print("")
 
#Operaciones Básicas
a1s=a1+7 #suma+7  
print("a1s =",a1s)
print("")
a1m=a1*3 #multiplica x 3
print("a1m =",a1m)
print("")
a1sen=np.sin(a1) #valores de Seno en Radianes
print("a1sen =",a1sen)

print("")
a2=np.array([[0,np.pi],[np.pi/2,np.pi/3]])
print("")
print("a2 = ",a2 )
print("")
a3=np.sin(a2) #valores de Seno en Radianes
print("a3 =",a3)

print("") 

#Otra forma de escribir matrices

am=np.array([
	[0,1,2,3],
	[4,5,6,7],
	[8,9,10,11],
	])
print(am)
#array 
