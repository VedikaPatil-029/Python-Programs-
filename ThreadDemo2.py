import threading 

def demo():
     print("insiide demo:",threading.get_ident())

def main():
    print("insiide main:",threading.get_ident())

    demo()

if __name__ == "__main__":
    main()