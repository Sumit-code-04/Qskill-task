import numpy as np

def get_matrix(name):
 r=int(input("Rows:")); c=int(input("Cols:")); data=[]
 for i in range(r):
  data.append(list(map(float,input(f"Row {i+1}: ").split())))
 return np.array(data)
