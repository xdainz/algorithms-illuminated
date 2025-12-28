
def karatsuba(x, y):
  
  # early return if its a 1 digit mult
  if x < 10 or y < 10:
    return x * y

  else:
    m = max(len(str(x)), len(str(y))) // 2
    n = m * 2

    a, b = x // (10 ** m), x % ( 10 ** m)
    c, d = y // (10 ** m), y % ( 10 ** m)

    ac = karatsuba(a, c)
    bd = karatsuba(b, d)
    adbc = karatsuba((a + b), (c + d)) - ac - bd

    result = ac * (10 ** n) + adbc * (10 ** m) + bd 
    return result

if __name__ == "__main__":
  res = karatsuba(3141592653589793238462643383279502884197169399375105820974944592, 2718281828459045235360287471352662497757247093699959574966967627)
  
  print(f'{res:_d}')