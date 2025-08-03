import numpy as np

def gaussJordanElimination(a_mat, b_mat):
  if(a_mat.shape[0] != a_mat.shape[1]):
    print("Error : Square matrix not given.")
    return
  if(b_mat.shape[1]>1 or b_mat.shape[0] != a_mat.shape[0]):
    print("Error : Constant matrix size is incorrect.") 
    return
  aug_mat=np.concatenate((a_mat,b_mat),axis=1,dtype=float)
  print(f"The augmented matrix :\n{aug_mat}")
  #Convert into Diagonal Matrix
  i=0
  n=len(b_mat)
  x=np.zeros(n)

  while i<n:
    if(aug_mat[i][i]==0):
      print("Divide By Zero Error.")
      return
    for j in range(n):
      if i!=j:
        factor=aug_mat[j][i]/aug_mat[i][i]
        aug_mat[j]=aug_mat[j]-aug_mat[i]*factor
      aug_mat[i]/=aug_mat[i][i]
    i=i+1  

  print(f"Reduced Row Echelon Form :\n{aug_mat}")
  print("Solution : ")
  for i in range(n):
    x[i]=aug_mat[i][n]
    print(f"x{i} = {x[i]}")

  

# variable_matrix=np.array([[2,1,-1],[-3,-1,2],[-2,1,2]])
# constant_matrix=np.array([[8],[-11],[-3]])
# ans 2 3 -1

n=int(input("Enter number of variables : "))
variable_matrix=np.zeros((n,n))
constant_matrix=np.zeros((n,1))
for i in range(n):
    variable_matrix[i]=np.array(list(map(float,input(f"Enter the coefficient of variable of {i+1}th equation : ").split())))
for i in range(n):
  constant_matrix[i][0]=float(input(f"Enter the constants of {i+1}th equation: "))

gaussJordanElimination(variable_matrix,constant_matrix)