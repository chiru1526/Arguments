def total_calc(bill,tip):
   total = bill*(1+0.01*tip)
   print("Total Amount=",total)
 
a=int(input("Enter Bill Amount: "))
b=int(input("Enter Tip Percentage: "))
total_calc(a,b) 

    

