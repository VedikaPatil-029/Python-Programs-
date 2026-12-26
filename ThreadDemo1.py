import threading 

def main():
    print("insiide main:",threading.get_ident())

if __name__ == "__main__":
    main()