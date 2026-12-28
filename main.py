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
                print("  mkdir - Creates a directory")
                print("  rmdir - Removes an empty directory")
                print("  touch - Creates an empty file")
                print("  rm    - Removes a file")
                print("  ls    - Lists files and directories")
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
                    print("That is not a directory, use mkdir to make that directory.")
                except PermissionError:
                    print("Access denied.")

            elif command.startswith("mkdir"):
                folder = command[6:].strip('"')

                try:
                    os.mkdir(folder)
                    print("Directory created.")
                except FileExistsError:
                    print("That directory already exists.")
                except PermissionError:
                    print("Permission denied.")

            elif command.startswith("rmdir"):
                folder = command[6:].strip('"')

                try:
                    os.rmdir(folder)
                    print("Directory removed.")
                except FileNotFoundError:
                    print("Directory wasnt found.")
                except OSError:
                    print("Directory is not empty or cant be removed.")
            
            elif command.startswith("touch "):
                file_name = command[6:].strip('"')

                try:
                    with open(file_name, "x") as file:
                        pass
                    print("File created.")
                except FileExistsError:
                    print("That file already exists.")
                except PermissionError:
                    print("Access denied.")
                except FileNotFoundError:
                    print("Directory wasnt found.")

            elif command.startswith("rm "):
                file_name = command[3:].strip('"')

                try:
                    os.remove(file_name)
                    print("File removed.")
                except FileNotFoundError:
                    print("File wasnt found.")
                except PermissionError:
                    print("Access denied.")
                except IsADirectoryError:
                    print("That is a directory, use rmdir instead.")

            elif command == "ls":
                for item in os.listdir():
                    print(item)

            else:
                print(f"Unknown command: {command}")

        except KeyboardInterrupt:
            print("\nUse 'exit' to quit")

if __name__ == "__main__":
    main()
        
