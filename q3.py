def remove(string):
  n = int(input("Enter the index to remove: "))
  a = ""
  for i in range(len(string)):
    if i != n:
      a += string[i]
  return a


s = input("Enter a string: ")
print("Modified string:", remove(s))
