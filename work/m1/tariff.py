def compute_bill(kwh):
    try: 
        kwh = float(kwh)
    except ValueError:
        print("Please enter a number")
    else:
        above600 = 0
        threeto6 = 0
        below300 = 0
        if kwh >= 600:
            above600 = kwh - 600
            threeto6 = 300
            below300 = 300
        elif kwh >= 300:
            threeto6 = kwh - 300
            below300 = 300
        else:
            below300 = kwh

        bill = below300*0.3 + threeto6*0.35 + above600*0.4
        return f"Electricity bill: ${bill:.2f}"

# a function that returns a value is far more valuable than one that simply print it because we can use the returned value in other calculations, and also print it if we want so we don't lose any functionality

def main():
    usage = input("Enter your electricity use in kWh: ")
    print(compute_bill(usage))

if __name__ == '__main__':
    main()