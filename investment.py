import math

def main():
    print("Choose either 'investment' or 'bond' from the menu below to proceed:\n")
    print("investment - to calculate the amount of interest you'll earn on your investment")
    print("bond       - to calculate the amount you'll have to pay on a home loan.\n")

    user_choice = input("Enter either 'investment' or 'bond' from the menu above: ").strip().lower()

    if user_choice == "investment":
        deposit = float(input("Enter the amount of money you are depositing: "))
        interest_rate = float(input("Enter the interest rate (e.g., 8 for 8%): "))
        years = float(input("Enter the number of years you plan to invest: "))
        interest = input("Do you want 'simple' or 'compound' interest? ").strip().lower()

        r = interest_rate / 100  # convert percentage to decimal

        if interest == "simple":
            total_amount = deposit * (1 + r * years)
            print(f"\nTotal amount after {years} years with simple interest: R{total_amount:.2f}")

        elif interest == "compound":
            total_amount = deposit * math.pow((1 + r), years)
            print(f"\nTotal amount after {years} years with compound interest: R{total_amount:.2f}")

        else:
            print("\nInvalid interest type. Please choose either 'simple' or 'compound'.")

    elif user_choice == "bond":
        house_value = float(input("Enter the present value of the house (e.g., 1000000): "))
        interest_rate = float(input("Enter the annual interest rate (e.g., 7 for 7%): "))
        months = int(input("Enter the number of months you plan to repay the bond: "))

        annual_rate = interest_rate / 100
        monthly_rate = annual_rate / 12

        repayment = (monthly_rate * house_value) / (1 - math.pow((1 + monthly_rate), -months))
        print(f"\nYour monthly repayment is: R{repayment:.2f}")

    else:
        print("\nInvalid input. Please choose either 'investment' or 'bond'.")

if __name__ == "__main__":
    main()
