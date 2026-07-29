save_money = int(input("Enter your current balance: "))
month = int(input("Enter the number of months you want to save: "))
interest_rate1 = 0.05  # 5% interest rate
interest_rate2 = 0.04  # 5% interest rate

if(month > 6 and save_money > 5000):
    total_savings = save_money * (1 + interest_rate1) ** month
    print(f"After {month} months, your total savings will be: {total_savings:.2f}") 
elif(month <= 6 and save_money <= 5000):
    total_savings = save_money * (1 + interest_rate2) ** month
    print(f"After {month} months, your total savings will be: {total_savings:.2f}")    
else:
    print("You do not meet the criteria for the interest rates.")
