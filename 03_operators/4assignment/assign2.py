print("enter the money")
money=int(input())
pocket=int(input("enter the pocket money"))
foodcost=int(input("enter the food cost"))
money+=pocket
money-=foodcost
money//=2
print(money)