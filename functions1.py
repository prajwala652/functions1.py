# if we use a block multiple times---> block using
#if we use a block multiple time with different inputs--->reusable block.


#block means set of tasks/instructions.
#To reduce the length of the code

"""
A function is a reusable block of code/statements that performs specific task.
it helps organize code and avoid repetations unnecessarily.

"""
#static functiom:function which gives always same output without taking inputs.
def sample():
    print("hello i am sample function")

sample()

#dynamic function:functions which gives different outputs based on given inputs.
"""
while building dyanmic functions, we should take inputs.
inputs should take in the  form of parameters/agruments while using functions.

eg:def sample(name,city):
   print(name,city)

   sample('kiran','hyd') kiran and hyd are argumrnts
   sample('harish','nlr')

   count of parameters and arguments should be equal always.
   always positions of parms and args should be match

Interpreter will go to function call intially,then enter inside the function body with the arguments.


In dynamic functions we have few types based on how we are passing arguments.
1.positional arguments
2.default parameter--> when ever we have default values which shouldnot be changed inside the function.
 always default params should be end of the parms.
 default parms can be overwrite if we pass a value through arguments.
3.arbitrary arguments(*args):
whenever  we dont know the count of arguemnts to be pass then we should use this arbitrary arguments
all the agruments can be assign to single parms in the tuple format
we should add * before the parms name.
4.keyword arbitrary arguments()--->
whenever we dont know the specific order of arguments to be follow, then we will pass arguments with variable names
then those arguments can be assign to single params in the form of a dictionary.
"""

# print(x)
# x=5

def greetings(name,city):
    print(f"{name} is from {city}")

greetings('harish','nlr')
greetings('kiran','guntur')
greetings('akhil','nzb')


#default parameters

def function2(y,z,x=25):
    print(x,y,z)

function2(4,5,20)

def students_info(name,city,institute="10000coders"):
   print(f"{name} is from {city} and joined in {institute}")
students_info('prajwala','NZB')
students_info('lucky','nirmal')

def billing(item,price,quantity,gst=0.05):
    total_bill=price*quantity+gst*(price*quantity)
    print(f"total bill for {item} is {total_bill}")
billing("dosa",25,2)
billing("poori",30,4)


def students(*p):
    print(p)
students('rama','sita','laxman','hanuman')
students('harish')
students('kiran','akhil')



#1-rama 2-laxman 3-bharath

def ramayana(first,second,third):
    print(f"first one is {first},second one is {second},third one is {third}")
    

ramayana(third='bharath',first='rama',second='laxman')


#whenever we dont know count of args-->params/args
#whenever we dont know count/order---->args/parms
    

def  demo():
    print("hello")
    return 'function ends'
print(demo())