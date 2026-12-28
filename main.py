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
                print("  cd    - Change current directory")
                print("  exit  - Exit PyTerm")

            elif command == "clear":
                os.system("cls")

            elif command == "pwd":
                print(os.getcwd())

            elif command.startswith("cd"):
                path = command[3:].strip('"')

                try: os.chdir(path)
                except FileNotFoundError:
                    print("Directory wasnt found.")
                except NotADirectoryError:
                    print("That is not a directory, use mkdir (remove this text when mkdir command is made) to make that directory.")
                except PermissionError:
                    print("Access denied.")

            else:
                print(f"Unknown command: {command}")

        except KeyboardInterrupt:
            print("\nUse 'exit' to quit")

if __name__ == "__main__":
    main()
        
