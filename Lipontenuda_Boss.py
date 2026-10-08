import math

import turtle

t= turtle.Turtle()
t.pencolor("green")
t.screen.bgcolor("grey")
t.fillcolor("red")
t.speed(10)
t.hideturtle()

def title(text):

  print("\n"+"="*50)
  print(f"  {text.upper():^46}")
  print("="*50+"\n")

 
def triangle(t , a ,b,c ):
    
    anglebc=float(math.degrees(math.acos(b/c)))
    angleac=float(math.degrees(math.asin(b/c)))
    t.fd(b)
    t.lt(180-anglebc)
    t.fd(c)
    t.lt(180-angleac) 
    t.fd(a)

title( "Calculatore Per Lipotenuda v2.0") 
  
while True:    
     n=str(input("What's yer name, boss?\n") ) 
     if len(n)>0 and len(n)<10:
      break
     elif not n.find(" ")==-1:
       print("Really?")
       
     else:
       print("That's a long name ,chum!")
 
while True:
  
  print(f"Let's find the hypotinuse of the triangle, Capo {n}!")

  while True:
    try:
       Side_B=float(input("What's the length of Side B , boss?\n"))
       if Side_B>0 :
         break
       if Side_B<=0:
         print("No mate...")
         
       else:
         print("That ain't gonna work boss...try again!")

    except ValueError:
       print(f"Dios mio! That's not even a number, {n}! Try again!")

  while True:
    try:
        Side_A=float(input("What's the length of Side A, boss?\n"))
        if Side_A>0:
         print("'kay!")
         break
        if Side_A<=0:
         print("No mate...")

        else:
         print("Non va bene, boss...")
    except ValueError:
        print("Numbers only, boss...try again!")
    

  Side_C=round(math.sqrt(pow(Side_A,2)+(pow(Side_B,2))))

  print(f"L'ipotenusa is equal to {Side_C} , Don {n}...Penso... ")

  while True:
    draw=input("Want me to ''execute'' it, boss?(Y/N)\n")
    if draw=="Y" or draw=="y":
     print("'kay , boss!")
     t.begin_fill()
     triangle(t, Side_A*10, Side_B*10, Side_C*10 )
     t.end_fill()
     break 
  
    if draw=="N" or draw== "n": 
     print("Va bene...")
     break
    else:
     print(f"Either Y or N , {n}!") 
 
  while True:
    try_again=input(f"Wanna try again,{n}?(Y/N)\n")
    if try_again=="Y" or try_again=="y":
      print("Your orders , boss. Let's get!")
      break
   
       
    if try_again=="N" or try_again=="n":
      print("Okay , boss...")     
    else:
      print(f"Either Y or N , {n}!") 

    turtle.undo()
    turtle.reset()

