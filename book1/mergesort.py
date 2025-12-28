
# inputs unordered n long array
# returns sorted array
def mergesort(array: list) -> list:
  n = len(array)
  m = n // 2

  # base cases
  if n <= 1:
    return array

  else:
   c = mergesort(array[:m])
   d = mergesort(array[m:])
   
   return merge(c, d)
   

def merge(arr1: list, arr2:list) -> list:
  merged = []
  i, j = 0, 0

  # append smaller value while in range of both lists
  while i < len(arr1) and j < len(arr2):
    if arr1[i] == arr2[j]:
      merged.append(arr1[i])
      merged.append(arr2[j])
      i+=1
      j+=1
    
    elif arr1[i] < arr2[j]:
      merged.append(arr1[i])
      i+=1
    else:
      merged.append(arr2[j])
      j+=1
  
  # append remaining arr1 values
  while i < len(arr1):
    merged.append(arr1[i])
    i+=1

  # append remaining arr2 values
  while j < len(arr2):
    merged.append(arr2[j])
    j+=1
           
  return merged

arr = [5, 4, 1, 3, 8, 7, 2, 6, 3]

print(mergesort(arr))