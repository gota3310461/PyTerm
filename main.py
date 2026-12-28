import os 
import subprocess
import sys

VERSION = "0.1.0 Alpha"

def main ():
    print(f"PyTerm v{VERSION}")
    print("Type 'help' for a list of available commands")

    while True:
        try:
            command = input(f"{os.getcwd()} > ").strip()

            if not command:
                continue

            elif command == "exit":
                print("See you later!")
                break

            elif command == "help":
                print("Available commands:")
                print("  help  - Show commands")
                print("  clear - Clears terminal")
                print("  pwd   - Prints current directory")
                print("  exit  - Exit PyTerm")

            elif command == "clear":
                os.system("cls")

            elif command == "pwd":
                print(os.getcwd())

            else:
                print(f"Unknown command: {command}")

        except KeyboardInterrupt:
            print("\nUse 'exit' to quit")

if __name__ == "__main__":
    main()
        
