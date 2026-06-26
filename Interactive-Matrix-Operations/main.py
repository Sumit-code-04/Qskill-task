from matrix_input import get_matrix
from matrix_operations import add,sub,mul
from utils import print_menu
m1=get_matrix("Matrix1"); m2=get_matrix("Matrix2")
while True:
 print_menu(); ch=input("Choice:")
 if ch=="1": print(add(m1,m2))
 elif ch=="2": print(sub(m1,m2))
 elif ch=="3": print(mul(m1,m2))
 elif ch=="4": break
