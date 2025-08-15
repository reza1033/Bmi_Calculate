from colorama import Fore

while True:
    weight = int(input("enter your weight: "))  # Get Weight
    height = int(input("enter your height: "))  # Get height

    mheight = height / 100  # Convert height to centimeters

    bmi = weight / mheight ** 2  # Calculation Bmi

    if bmi < 18.5:
        print(Fore.CYAN + f"bmi:{bmi}\nunder weight")
    elif 18.5 <= bmi <= 24.9:
        print(Fore.GREEN + f"bmi:{bmi}\nnormal weight")
    elif 25 <= bmi <= 29.9:
        print(Fore.YELLOW + f"bmi:{bmi}\nover weight")
    elif 30 <= bmi <= 34.9:
        print(Fore.RED + f"bmi:{bmi}\nobesity class1")
    elif 34 <= bmi <= 39.9:
        print(Fore.RED + f"bmi:{bmi}obesity class2")
    elif bmi >= 40:
        print(Fore.MAGENTA + f"bmi:{bmi}obesity class3")
    else:
        print("somthing wrong try again...")

    cont = input('Do you want us to calculate again?(y or n)')
    if cont.lower() == 'n':
        print('Bye')
        break
