This program is a tool to find pathways of documents in a directory and manage dsu file
When the program is operated, you program by administrator mode or user mode:

User mode:
The user mode will have instructive interaction user interface to use.

Administrator mode:
Command must structured in following format:

[command] [input] [-options] [input]

Command:
L: list documents in the specified directory
C: create a .dsu file with given name (must have option "-n")
D: delete a .dsu file by given path
R: read from given .dsu file path and print its content
O: Open a dsu file
E: Edit an opened dsu file
P: Print an opened dsu file
Q: quit the program


Input:
You should input an existing directory pathway after the command. 
If the pathway is not exist, error message will be displayed

-options
For L:
-r: Output all directory content recursively, including directory and files
-f: Output only files in this directory
-r -f: Output only files in this directory recursively
-s: Output only files that match a given file name in this directory, an input of file name is required, or it will print empty line
-r -s: Output only files that match a given file name in this directory recursively, an input of file name is required, or it will print empty line
-e: Output only files that match a given file extension, an input of extension is required, or it will print empty line
-r -e: Output only files that match a given file extension recursively, an input of extension is required, or it will print empty line

For C:
-n: name the .dsu file created from command C by input value after it

For E:
-usr: Edit username
-pwd: Edit password\n"
-bio: Edit user description
-addpost: Add a post
-delpost: Delete a post by index

For P:
-usr: Print username
-pwd: Print password
-bio: Print bio
-posts: Print all posts
-post [id]: Print post with given id
-all: Print all content
-upload: Upload post with given id to the server

For -upload:
When the post consist following tags, it will substitute tag by following content from API call:
@weather: today's weather from OpenWeather
@temperature: today's temperature from OpenWeather
@coordinate: current coordinate from OpenWeather
@humidity: today's humidity from OpenWeather
@city: current city from OpenWeather
@lastfm: tag of an album from LastFM

