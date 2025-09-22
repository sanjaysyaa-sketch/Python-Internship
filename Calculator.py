def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def mul(a,b):
    return a*b
def div(a,b):
    if b==0:
        return "ZeroDivisionError,Can't Divide by Zero"
    else:
        return a/b
def get_number(prompt):
    while True:
        s=input(prompt).strip()
        if s.lower()=="exit":
            print("goodbye")
            break
        try:
            return int(s)
        except ValueError:
            try:
                return float(s)
            except ValueError:
                print("Print a valid number\n")
def main():
    print("\nSIMPLE CALCULATOR and type 'exit' to quit..")
    ops={"+" : add, "-" : sub, "*" : mul, "/" : div}
    try:
        while True:
            op=input("\nChoose operation (+, -, *, /) or 'exit': ").strip()
            if op.lower()=="exit":
                print("Goodbye")
                break
            if op not in ops:
                print("Invalid operation. Choose any one from + , - , * , / ")
                continue
            a=get_number("Enter a first number or type exit to quit :")
            if a is None:
                return "Goodbye"
            b=get_number("Enter second number :")
            if b is None:
                return "Goodbye"
            result=ops[op](a,b)
            print("Result:",result)
    except KeyboardInterrupt:
        print("\nInterrupted.Goodbye")

if __name__=="__main__":
    main()
