import random
import time
import string

print("""██████╗░░█████╗░░██████╗░██████╗██╗░░░░░░░██╗░█████╗░██████╗░██████╗░  ░██████╗░███████╗███╗░░██╗
██╔══██╗██╔══██╗██╔════╝██╔════╝██║░░██╗░░██║██╔══██╗██╔══██╗██╔══██╗  ██╔════╝░██╔════╝████╗░██║
██████╔╝███████║╚█████╗░╚█████╗░╚██╗████╗██╔╝██║░░██║██████╔╝██║░░██║  ██║░░██╗░█████╗░░██╔██╗██║
██╔═══╝░██╔══██║░╚═══██╗░╚═══██╗░████╔═████║░██║░░██║██╔══██╗██║░░██║  ██║░░╚██╗██╔══╝░░██║╚████║
██║░░░░░██║░░██║██████╔╝██████╔╝░╚██╔╝░╚██╔╝░╚█████╔╝██║░░██║██████╔╝  ╚██████╔╝███████╗██║░╚███║
╚═╝░░░░░╚═╝░░╚═╝╚═════╝░╚═════╝░░░╚═╝░░░╚═╝░░░╚════╝░╚═╝░░╚═╝╚═════╝░  ░╚═════╝░╚══════╝╚═╝░░╚══╝""")

def pass_options():
    print("Choose an option for your password:\n  1) Advanced?\n  2) Simple?")
    choice = int(input("Put option here:"))
    time.sleep(1)
    characters = int(input('How many characters do you want?'))

    if choice == 1:
            options1 = string.printable
            generated_password = ''.join(random.choices(options1, k=characters))
            print(f'Your password is:',generated_password)
            print(f'Save password. Closing in 30 seconds...', time.sleep(30))
    elif choice == 2:
            options2 = string.ascii_letters
            generated_password = ''.join(random.choices(options2, k=characters))
            print(f'Your password is:', generated_password)
            print(f'Save password. Closing in 30 seconds...', time.sleep(30))
    else:
        print('[ERROR] Please enter 1 or 2...')

print('Please wait...')
time.sleep(2)
pass_options()