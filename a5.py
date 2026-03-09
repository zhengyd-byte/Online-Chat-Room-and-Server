# a3.py

# Starter code for assignment 3 in ICS 32
# Programming with Software Libraries in Python

# Replace the following placeholders with your information.

# Zhengyu Dong
# zhengyd6@uci.edu
# 29364041
"""
This module provide text based operating system of file explorer
"""

from pathlib import Path
import ui
from Profile import Profile

PORT = 2021
WELCOME_MESSAGE = "Welcome!"
USER_MENU = ("L: List path of documents in specified directory\n"
             "C: Create dsu file\n"
             "D: Delete dsu file\n"
             "R: Read a dsu file content\n"
             "O: Open a dsu file\n"
             "E: Edit an opened dsu file\n"
             "P: Print an opened dsu file\n"
             "Q: Quit\n")
L_OPTION_MESSAGE = "\nGreat, which option you want to have?"
L_OPTION_MENU = ("no options: press ENTER \n"
                 "-r: Output all directory content recursively\n"
                 "-f: Output file in given directory\n"
                 "-r -f: Output files in given directory recursively\n"
                 "-s: Output files that match a "
                 "given name in given directory\n"
                 "-r -s: Output files that match a given"
                 " name in given directory recursively\n"
                 "-e: Output files that match a given extension\n"
                 "-r -e: Output files that match a"
                 " given extension recursively\n")
L_PATH_MESSAGE = "Great, please type the path of document or directory\n"
C_FILENAME_MESSAGE = "Please enter the name of dsu file\n"
C_PATH_MESSAGE = "Please enter the path to store the dsu file\n"
D_PATH_MESSAGE = "Please enter the path of dsu file to delete\n"
R_PATH_MESSAGE = "Please enter the path of dsu file to read\n"
O_PATH_MESSAGE = "Please enter the path of dsu file to load\n"
E_OPTION_MESSAGE = "Great, which option you want to have?"
E_OPTION_MENU = ("-usr: Edit username\n"
                 "-pwd: Edit password\n"
                 "-bio: Edit user description\n"
                 "-addpost: Add a post\n"
                 "-delpost: Delete a post by index\n")
P_OPTION_MESSAGE = "Great, which option you want to have?"
P_OPTION_MENU = ("-usr: Print username\n"
                 "-pwd: Print password\n"
                 "-bio: Print bio\n"
                 "-posts: Print all posts\n"
                 "-post [id]: Print post with given id\n"
                 "-all: Print all content\n"
                 "-upload: Upload post with given id "
                 "to the server\n")


def ui_command(user_command, user_data, data_path, user_input_parameter=""):
    """
    This function is using to determine command that user insert from
    interactive system
    """
    try:
        if user_command == "Q":
            print("Bye bye!")

        elif user_command == "L":
            _command_l(user_command, user_data, data_path,
                       user_input_parameter)

        elif user_command == "C":
            user_input_parameter = [input(C_FILENAME_MESSAGE)]
            input_path = input(C_PATH_MESSAGE)
            if input_path == "" or input_path.isspace():
                raise ui.InvalidPathError
            user_data, data_path = ui.command_c(input_path,
                                                user_input_parameter,
                                                user_data, data_path)

        elif user_command in ["D", "R", "O"]:
            options = []
            input_path = input(_message_select(user_command))
            user_data, data_path = ui.command(user_command, input_path,
                                              options, user_input_parameter,
                                              PORT, user_data, data_path)
            print()

        elif user_command == "E":
            try:
                options, user_input_parameter = _command_e()
                user_data, data_path = ui.command_e(options,
                                                    user_input_parameter,
                                                    user_data, data_path)
            except ui.InvalidOptionError as exc:
                raise ui.InvalidOptionError from exc

        elif user_command == "P":
            input_path, options, user_input_parameter = _command_p()
            user_data, data_path = ui.command(user_command, input_path,
                                              options, user_input_parameter,
                                              PORT, user_data, data_path)
        else:
            print("Invalid command\n")
        return user_data, data_path
    except ui.InvalidOptionError:
        return user_data, data_path
    except ui.InvalidPathError:
        print("ERROR, invalid path")
        return user_data, data_path


def _message_select(command: str) -> str:
    """
    This function selects path message for command D, R, O
    """
    if command == "D":
        return D_PATH_MESSAGE
    if command == "R":
        return R_PATH_MESSAGE
    if command == "O":
        return O_PATH_MESSAGE
    return None


def _command_l(user_command, user_data, data_path, user_input_parameter=""):
    """
    This function operate command L in interactive system
    """
    print(L_OPTION_MESSAGE)
    options = input(L_OPTION_MENU).split()
    if "-r" in options:
        if "-s" in options:
            user_input_parameter = [input("Please enter the file name\n")]
        elif "-e" in options:
            user_input_parameter = [input("Please enter the extension\n")]
        input_path = input(L_PATH_MESSAGE)
        ui.command(user_command, input_path, options,
                   user_input_parameter, PORT, user_data, data_path)
        print()

    elif "-f" in options or options == []:
        input_path = input(L_PATH_MESSAGE)
        ui.command(user_command, input_path, options,
                   user_input_parameter, PORT, user_data, data_path)
        print()

    elif "-s" in options:
        user_input_parameter = [input("Please enter the file name\n")]
        input_path = input(L_PATH_MESSAGE)
        ui.command(user_command, input_path, options,
                   user_input_parameter, PORT, user_data, data_path)
        print()

    elif "-e" in options:
        user_input_parameter = [input("Please enter the extension\n")]
        input_path = input(L_PATH_MESSAGE)
        ui.command(user_command, input_path, options,
                   user_input_parameter, PORT, user_data, data_path)
        print()
    else:
        print("ERROR, invalid command\n")


def _command_e():
    """
    This function operate command E in interactive system
    """
    print(E_OPTION_MESSAGE)
    options = input(E_OPTION_MENU).split()
    user_input_parameter = []
    for option in options:
        if option == "-usr":
            user_input = input("Enter new username:\n")
            user_input_parameter.append(user_input)
        elif option == "-pwd":
            user_input = input("Enter new password:\n")
            user_input_parameter.append(user_input)
        elif option == "-bio":
            user_input = input("Enter new description:\n")
            user_input_parameter.append(user_input)
        elif option == "-addpost":
            user_input = input("Enter new post:\n")
            user_input_parameter.append(user_input)
            if user_input.isspace():
                print("ERROR, can't add empty post")
                raise ui.InvalidOptionError
        elif option == "-delpost":
            user_input = input("Enter index of post:\n")
            user_input_parameter.append(user_input)
        else:
            print("ERROR, invalid option")
            raise ui.InvalidOptionError
        return options, user_input_parameter


def _command_p():
    """
    This function operate command P in interactive system
    """
    input_path = ""
    options = []
    user_input_parameter = []
    print(P_OPTION_MESSAGE)
    raw_options = input(P_OPTION_MENU).split()
    for i, parts in enumerate(raw_options):
        if parts[0] == "-":
            options.append(parts)
        else:
            if raw_options[i - 1][0] != "-" and i != 0:
                user_input_parameter.remove(raw_options[i - 1])
                raw_options[i - 1] += " " + raw_options[i]
                user_input_parameter.append(raw_options[i - 1])
            else:
                user_input_parameter.append(raw_options[i])

    return input_path, options, user_input_parameter


def main():
    """
    This function is the main fuction to run interactive system
    """
    is_true = True
    user_data = Profile()
    data_path = ""
    print(WELCOME_MESSAGE)
    while is_true:
        command = input(USER_MENU)
        if command == "admin":
            while is_true:
                command, input_path, options, user_input_parameter = ui.read()
                profile, profile_path = ui.command(command, input_path,
                                                   options,
                                                   user_input_parameter,
                                                   PORT, user_data, data_path)
                user_data = profile
                data_path = profile_path
                if command in ["E"]:
                    if data_path[-4:] == ".dsu" and Path(data_path).exists():
                        user_data.save_profile(data_path)
                        print("profile saved")
                    else:
                        print("fail to save profile")
                is_true = ui.loop(command)
            is_true = False
        profile, profile_path = ui_command(command,
                                           user_data, data_path)
        if command in ["Q", "E"]:
            if data_path[-4:] == ".dsu" and Path(data_path).exists():
                user_data.save_profile(data_path)
                print("profile saved")
            else:
                print("fail to save profile")
        user_data = profile
        data_path = profile_path
        is_true = ui.loop(command)


if __name__ == "__main__":
    main()
