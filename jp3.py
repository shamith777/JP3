import sys
if len(sys.argv) ==2:
  script_name=sys.argv[0]
  array=[name]*11
  array[10]=sys.argv[1]
else:
  array=[1,2,3,8,3,2,6,0,50]
  sum_of_elements = sum(array)
  print("sum of elements:",sum_of_elements)
  avg_of_elements = sum_of_elements/len(array)
print("Average of elements:",avg_of_elements)
print("Max Elements :",max(array))
print("Min Elements :",min(array))
