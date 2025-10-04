

#This program is a Retirement Planning

#Variable initialization
total_savings = 0
this_year_interest = 0
total_interest = 0
interest_rate = 0.03
years_worked = 1

#Ask user to enter the working years remaining and annual savings
working_years_remaining = int(input("Please enter the working years remaining: "))
annual_savings = float(input("Please enter the amount of money you can save each year: "))


#Calculate savings at the end of each year
while years_worked <= working_years_remaining:
    #The first year no interest income
    this_year_interest = annual_savings * (years_worked-1) * interest_rate
    total_interest = total_interest + this_year_interest
    total_savings = annual_savings * years_worked + total_interest

    if years_worked < 2:
        print(f"After working for {years_worked} year, "
              f"your interest income is ${total_interest:,.2f}" 
              f", and your total savings is ${total_savings:,.2f}")
    else:
        print(f"After working for {years_worked} years, "
              f"your interest income is ${total_interest:,.2f}" 
              f", and your total savings is ${total_savings:,.2f}")
 
    #loop control variable increment
    years_worked = years_worked + 1


#Calculate how many years the user can spend his/her savings after retirement

remaining_balance = total_savings
year_retired = 1
interest_income = 0
max_years_retired = 30
spending_each_year = 60000

print("-----------------------------------------------------------------------------------")
print(f"At the beginning of your retirement, your total saving is  ${total_savings:,.2f} ")


while year_retired <= max_years_retired and remaining_balance > 0:
    remaining_balance = remaining_balance - spending_each_year
    interest_income = remaining_balance * interest_rate
    remaining_balance = remaining_balance + interest_income
    #print(f"This year interest income is {interest_income:,.2f}")
    if year_retired < 2:
        print(f"After retirement for {year_retired} year, "
              f"your remaining savings is ${remaining_balance:,.2f}")
    else:
        print(f"After retirement for {year_retired} years, "
              f"your remaining savings is ${remaining_balance:,.2f}")
        
    year_retired = year_retired + 1

