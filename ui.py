# ui.py

# Zhengyu Dong
# zhengyd6@uci.edu
# 29364041
"""
This module provides functions of commands to run commandline
operating system
"""
from pathlib import Path
from Profile import Profile, Post, DsuFileError
import ds_client as client
from OpenWeather import OpenWeather
from LastFM import LastFM


OW_API = "2571bd229aca5f24a1f48caab22c7bec"
LFM_API = "f1514e9ac0350e594d7c1acc59adb772"


class InvalidOptionError(Exception):
    """
    The exception that is raised when there is invalid option
    """


class InvalidPathError(Exception):
    """
    The exception that is raised when there is invalid path
    """


def read(input_path="", options="", user_input_parameter=""):
    """
    This function is using for parsing user command to
    program_command, input_path, options, user_input_parameter
    """
    original_command = input().split()
    options = []
    user_input_parameter = []
    program_command = original_command[0]

    if program_command in ("E", "P"):
        raw_options = original_command[1:]
        for i, parts in raw_options:
            if parts[0] == "-":
                options.append(parts)
            else:
                if raw_options[i - 1][0] != "-" and i != 0:
                    user_input_parameter.remove(raw_options[i - 1])
                    raw_options[i - 1] += " " + raw_options[i]
                    user_input_parameter.append(raw_options[i - 1])
                else:
                    user_input_parameter.append(raw_options[i])

    elif len(original_command) >= 2:
        input_path = original_command[1]
        raw_options = original_command[2:]

        for i in raw_options:
            if "-" in i:
                options.append(i)
                break
            input_path = input_path + " " + i

        if len(options) != 0:
            for option in options:
                index = original_command.index(option)
            raw_options = original_command[index + 1:]
            for i in enumerate(raw_options):
                if raw_options[i][0] == "-":
                    options.append(raw_options[i])
                else:
                    user_input_parameter.append(raw_options[i])
    # print(program_command, input_path, options, user_input_parameter)
    return program_command, input_path, options, user_input_parameter


def command(program_command, input_path, options,
            user_input_parameter, port, user_data, data_path):
    """
    This function process the parsed command and calling
    functions to operate commands
    """
    list_of_command = ["L", "C", "D", "R", "O", "E", "P"]
    input_path = Path(input_path)
    try:
        if program_command in list_of_command:
            if program_command == "Q":
                pass
            elif program_command == "L":
                print()
                command_l(input_path, options,
                          _l_option, user_input_parameter)
                print()
            elif program_command == "C":
                if "-n" in options and len(user_input_parameter) != 0:
                    user_data, data_path = command_c(input_path,
                                                     user_input_parameter,
                                                     user_data, data_path)
                else:
                    raise InvalidOptionError
            elif program_command == "D":
                if input_path != "":
                    command_d(input_path)
                else:
                    raise InvalidPathError

            elif program_command == "R":
                command_r(input_path)

            elif program_command == "O":
                profile, profile_path = command_o(input_path,
                                                  user_data, data_path)
                user_data, data_path = profile, profile_path

            elif program_command == "E":
                command_e(options, user_input_parameter, user_data, data_path)

            elif program_command == "P":
                command_p(options, user_input_parameter, port,
                          user_data, data_path)
        else:
            raise InvalidOptionError
        return user_data, str(data_path)
    except FileNotFoundError:
        print("ERROR, wrong file pathway, please insert a valid file path")
        return user_data, data_path
    except InvalidOptionError:
        print("ERROR, invalid command or combination of commands")
        return user_data, data_path
    except InvalidPathError:
        print("ERROR, no path is given")
        return user_data, data_path


def command_l(input_path: Path, options: list,
              function: callable, user_input_parameter=None):
    """
    This function is the function for processing command L
    """
    for files in sorted(input_path.iterdir()):
        if function(options, files, user_input_parameter) is True:
            print(files)
        if files.is_dir() and "-r" in options:
            command_l(files, options, _l_option, user_input_parameter)


def _l_option(option: list, file: Path, user_input_parameter: list) -> bool:
    """
    This function is the function to determine the options in
    command L
    """
    if "-f" in option:
        return file.is_file()
    if "-s" in option:
        if file.name in user_input_parameter:
            return True
        return False
    if "-e" in option:
        if file.suffix in user_input_parameter:
            return True
        return False
    if "-r" in option:
        return True
    if len(option) == 0:
        return True
    raise InvalidOptionError


def command_c(input_path, user_input_parameter, user_data, data_path):
    """
    This function is the function for processing command C
    """
    user_input = read_user_input(user_input_parameter)
    file_path = Path(input_path) / Path(user_input + ".dsu")
    try:
        if file_path.exists():
            print("file already exist, loading file data")
            user_data, data_path = command_o(str(file_path),
                                             user_data, data_path)
            raise InvalidOptionError

        print(file_path)
        username, password, dsuserver, bio = (None, None, None, None)

        username = _c_option(username, "username")
        password = _c_option(password, "password")
        dsuserver = _c_option(dsuserver, "dsu server address")
        bio = _c_option(bio, "user description")

        file_path.touch()
        user_data = Profile(username=username, password=password,
                            dsuserver=dsuserver)
        user_data.bio = bio
        data_path = str(file_path)
        print("file created successfully\n")
        user_data.save_profile(data_path)
        print("profile saved")
        return user_data, data_path
    except InvalidOptionError:
        return user_data, data_path


def _c_option(variable: None, string: str):
    """
    This function is the function to process input in command C
    """
    print(f"Please enter {string}:")
    variable = input()
    if string in ["username", "password"]:
        if variable.isspace() or " " in variable or variable == "":
            print(f"ERROR, invalid {string}")
            raise InvalidOptionError

    if string in ["user description", "dsu server address"]:
        if variable.isspace() or variable == "":
            print(f"ERROR, {string} can't be empty")
            raise InvalidOptionError
    return variable


def command_d(input_path):
    """
    This function is the function for processing command D
    """
    input_path = Path(input_path)
    try:
        if input_path.exists():
            if str(input_path)[-4:] == ".dsu":
                input_path.unlink()
                print(input_path, "DElETED")
            else:
                print("ERROR, not a dsu file")
        else:
            raise FileNotFoundError
    except FileNotFoundError:
        print("ERROR, file not found")


def command_r(input_path):
    """
    This function is the function for processing command R
    """
    input_path = Path(input_path)
    try:
        if input_path.exists():
            if str(input_path)[-4:] == ".dsu":
                with input_path.open("r", encoding="utf-8") as file:
                    file_content = file.readlines()
                    if file_content == []:
                        print("EMPTY")
                    else:
                        for lines in file_content:
                            print(lines)
            else:
                print("ERROR, not a dsu file")
        else:
            raise FileNotFoundError
    except FileNotFoundError:
        print("ERROR, file not found")


def command_o(input_path, user_data, data_path):
    """
    This function is the function for processing command O
    """
    try:
        profile = Profile()
        profile.load_profile(input_path)
        print("given file have been loaded")
        print(f"username: {profile.username}\n"
              f"password: {profile.password}\n"
              f"bio: {profile.bio}\n")
        return profile, input_path

    except DsuFileError:
        print("ERROR, file not found")
        return user_data, data_path


def command_e(options, user_input_parameter, user_data, data_path):
    """
    This function is the function for processing command E
    """
    if len(options) != len(user_input_parameter):
        print("ERROR, missing content to change")
        return user_data, data_path
    if data_path == "":
        print("ERROR, file have not been loaded yet")
        return user_data, data_path

    for i, option in enumerate(options):
        value = user_input_parameter[i]
        if option == "-usr":
            user_data.username = value

        elif option == "-pwd":
            user_data.password = value

        elif option == "-bio":
            user_data.bio = value

        elif option == "-addpost":
            addpost = value
            addpost = Post(addpost)
            user_data.add_post(addpost)

        elif option == "-delpost":
            delpost = value
            try:
                if delpost.isnumeric():
                    delpost = int(delpost)
                    if user_data.del_post(delpost):
                        print("Post removed succesfully")
                    else:
                        print("ERROR, unable to delete non-exist posts")
                else:
                    print("ERROR, invalid post id")
            except IndexError:
                print("ERROR, index out of range")
        else:
            print("ERROR, invalid option")
            return user_data, data_path
        profile = user_data
        print("Edit complete")
        return profile, data_path


def command_p(options, user_input_parameter, port, user_data, data_path):
    """
    This function is the function for processing command P
    """
    option_list = ["-usr", "-pwd", "-bio", "-posts",
                   "-post", "-all", "-upload"]
    if data_path == "":
        print("ERROR, file have not been loaded yet")
        return user_data, data_path

    for option in options:
        if option not in option_list:
            print("ERROR, invalid option")
            break

        if option == "-usr":
            print(f"username: {user_data.username}")
            print()

        if option == "-pwd":
            print(f"password: {user_data.password}")
            print()

        if option == "-bio":
            print(f"bio: {user_data.bio}")
            print()

        if option == "-posts":
            _p_option_posts(user_data)

        if option == "-post":
            post_list = user_data.get_posts()
            if post_list == []:
                print("There is currently no posts")
            else:
                try:
                    post_id = user_input_parameter[0]

                    if post_id.isnumeric():
                        post = post_list[int(post_id)]["entry"]
                        print(f"{post_id}. {post}")
                    else:
                        print("ERROR, invalid post id")
                except IndexError:
                    print("ERROR, index out of range")
            print()
        if "-all" in options:
            print(f"username: {user_data.username}")
            print(f"password: {user_data.password}")
            print(f"bio: {user_data.bio}")
            print("posts:")
            _p_option_posts(user_data)
            print()
        if "-upload" in options:
            _p_option_upload(port, user_data, data_path)
    return user_data, data_path


def _p_option_posts(user_data: Profile):
    """
    This function is the function for printing all posts
    in command P
    """
    post_list = user_data.get_posts()
    if post_list == []:
        print("There is currently no posts")
    else:
        for i, posts in enumerate(post_list):
            post = posts["entry"]
            print(f"{i}. {post}")
    print()


def _p_option_upload(port: int, user_data: Profile, data_path: str) -> None:
    """
    This function is the function for upload post to
    dsu server in command P
    """
    try:
        print("Which post you are goint to send?")
        command_p(["-posts"], [], port, user_data, data_path)
        post_list = user_data.get_posts()
        post_id = input()
        if post_id.isnumeric():
            u = user_data
            message = post_list[int(post_id)]["entry"]

            if "@lastfm" in message:
                last_fm = LastFM()
                last_fm.set_apikey(LFM_API)
                last_fm.load_data()
                message = last_fm.transclude(message)
            elif "@" in message:
                open_weather = OpenWeather()
                open_weather.set_apikey(OW_API)
                open_weather.load_data()
                message = open_weather.transclude(message)
            client.send(u.dsuserver, port, u.username,
                        u.password, message, u.bio)
            print()
        else:
            print("ERROR, invalid post id")
    except IndexError:
        print("ERROR, index out of range")


def read_user_input(user_input_parameter: list):
    """
    This function is the function for parse
    user_input_parameter in command C
    """
    user_input = user_input_parameter[0]
    if len(user_input_parameter) > 1:
        for i, val in enumerate(user_input_parameter):
            if i == 0:
                user_input = val
            else:
                user_input = user_input + " " + val
    return user_input


def loop(program_command: str):
    """
    This function is using for keep interactive system
    looping
    """
    list_of_command = ["L", "C", "D", "R", "O", "E", "P"]
    if program_command in list_of_command:
        return True
    if program_command == "Q":
        return False
    return True
