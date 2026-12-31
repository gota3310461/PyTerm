
import os
import subprocess
import sys
import shutil
import shlex

# pyterm version
VERSION = "0.1.0 Alpha"

def main():
    print(f"PyTerm v{VERSION}") # tells the version of pyterm to the user
    print("Type 'help' for a list of available commands")

    while True:
        try:
            command = input(f"{os.getcwd()} > ").strip()

            if not command:
                continue

            # exit command
            elif command == "exit":
                print("See you later!")
                break

            # help command
            elif command == "help":
                print("Available commands:")
                print("  help  - Show commands")
                print("  clear - Clears terminal")
                print("  pwd   - Prints current directory")
                print("  cd    - Change current directory")
                print("  mkdir - Creates a directory")
                print("  rmdir - Removes an empty directory")
                print("  touch - Creates an empty file")
                print("  rm    - Removes one or more files")
                print("  ls    - Lists files and directories")
                print("  cat   - Displays the contents of a file like an .txt file")
                print("  cpy   - Copies a file")
                print("  ren   - Renames a file")
                print("  mv    - Moves a file and directories")
                print("  what  - Useless pyterm support cuz they know nothing")
                print("  exit  - Exit PyTerm")

            # clear command
            elif command == "clear":
                os.system("cls")

            # pwd command
            elif command == "pwd":
                print(os.getcwd())

            # cd command
            elif command.startswith("cd"):
                path = command[3:].strip('"')

                if not path:
                    print(os.getcwd())
                    continue

                try:
                    os.chdir(path)
                except FileNotFoundError:
                    print("Directory wasnt found.")
                except NotADirectoryError:
                    print("That is not a directory, use mkdir to make that directory.")
                except PermissionError:
                    print("Access denied.")

            # mkdir command
            elif command.startswith("mkdir"):
                folder = command[6:].strip('"')

                try:
                    os.mkdir(folder)
                    print("Directory created.")
                except FileExistsError:
                    print("That directory already exists.")
                except PermissionError:
                    print("Permission denied.")

            # rmdir command
            elif command.startswith("rmdir"):
                folder = command[6:].strip('"')

                try:
                    os.rmdir(folder)
                    print("Directory removed.")
                except FileNotFoundError:
                    print("Directory wasnt found.")
                except OSError:
                    print("Directory is not empty or cant be removed.")

            # touch command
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

            # rm command
            elif command.startswith("rm "):
                files = command[3:].split(",")

                for file_name in files:
                    file_name = file_name.strip().strip('"')

                    try:
                        if os.path.isdir(file_name):
                            print(f"{file_name} is a directory, use rmdir instead.")
                            continue

                        os.remove(file_name)
                        print(f"Removed: {file_name}")
                    except FileNotFoundError:
                        print(f"File not found: {file_name}")
                    except PermissionError:
                        print(f"Access denied: {file_name}")
                    except IsADirectoryError:
                        print(f"{file_name} is a directory, use rmdir instead.")

            # ls command
            elif command == "ls":
                for item in os.listdir():
                    print(item)

            # cat command (kitteh)
            elif command.startswith("cat "):
                file_name = command[4:].strip('"')

                try:
                    with open(file_name, "r", encoding="utf-8") as file:
                        print(file.read())
                except FileNotFoundError:
                    print("File wasnt found.")
                except PermissionError:
                    print("Access denied.")
                except IsADirectoryError:
                    print("That is a directory, use ls instead.")
                except UnicodeDecodeError:
                    print("Could not read this file as text.")

            # cpy command
            elif command.startswith("cpy "):
                files = command[4:].split(maxsplit=1)

                if len(files) != 2:
                    print("Usage: cpy <source> <destination>")
                    continue

                source, destination = files

                try:
                    shutil.copy(source, destination)
                    print("File copied.")
                except FileNotFoundError:
                    print("Source file wasnt found.")
                except PermissionError:
                    print("Access denied.")
                except shutil.SameFileError:
                    print("Source and destination are the same file.")
                except IsADirectoryError:
                    print("Invalid directory.")
                    # ren command
            elif command.startswith("ren "):
                files = shlex.split(command[4:])

                if len(files) != 2:
                    print("Usage: ren <old_name> <new_name>")
                    continue

                old_name, new_name = files

                try:
                    os.rename(old_name, new_name)
                    print("File renamed.")
                except FileNotFoundError:
                    print("File wasnt found.")
                except FileExistsError:
                    print("A file with that name already exists.")
                except PermissionError:
                    print("Access denied.")
                except IsADirectoryError:
                    print("Invalid directory.")
                # mv command
            elif command.startswith("mv "):
                files = command[3:].split(maxsplit=1)

                if len(files) != 2:
                    print("Usage: mv <source> <destination>")
                    continue

                source, destination = files 

                if os.path.abspath(source) == os.path.abspath(destination):
                    print("Source and destination are the same.")
                    continue

                try: 
                    shutil.move(source, destination)
                    print("File moved.")
                except FileNotFoundError:
                    print("File wasnt found.")
                except PermissionError:
                    print("Access denied.")
                except shutil.Error as error:
                    print(f"Could not move: {error}")

                    # easter egg section 

            elif command == "what":
                print("wait what happened")
                input("tell: ")
                print("oh well idk bout that one")

            # this is when you run a commmand that doesnt exist
            else:
                print(f"Unknown command: {command}")

        except KeyboardInterrupt:
            print("\nUse 'exit' to quit")


if __name__ == "__main__":
    main()
