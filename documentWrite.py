
print("####################")
with open("document.txt", "a") as f:
  f.write("Now the file has more content!")

#open and read the file after the appending:
with open("document.txt") as f:
  print(f.read())
