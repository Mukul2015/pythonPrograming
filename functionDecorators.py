def changecase(func):
  def myinner():
    return func().upper()
  return myinner

@changecase
def myfunction():
  return "Hello Sally"

@changecase
def otherfunction():
  return "I am speed!"

print(myfunction())                           # HELLO SALLY
print(otherfunction())                        # I AM SPEED!

print("#########################")
def changecase(func):
  def myinner(x):
    return func(x).upper()
  return myinner

@changecase
def myfunction(nam):
  return "Hello " + nam

print(myfunction("kamal"))                   # HELLO KAMAL

print("#########################")
def changecase(func):
  def myinner(*arg, **number):
    return func(*arg, **number).upper()
  return myinner

@changecase
def myfunction(nam):
  return "Hello " + nam
print(myfunction("jhon"))                    # HELLO JHON   

print("#########################")
# Multiple decorators with argumants
def changecase(func):
  def myinner():
    return func().upper()
  return myinner

def addgreeting(func):
  def myinner():
    return "Hello " + func() + " Have a good day!"
  return myinner

@changecase
@addgreeting
def myfunction():
  return "Tobias"

print(myfunction())                        # HELLO TOBIAS HAVE A GOOD DAY!

print("#########################")
#Preserving Function Metadata

def changecase(func):
  def myinner():
    return func().upper()
  return myinner

@changecase
def myfunction():
  return "Have a great day!"

print(myfunction.__name__)                 # myinner
