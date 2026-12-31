"""
This module provides classes to build GUI for
Direct Message Chat
"""
import tkinter as tk
from tkinter import ttk, filedialog, simpledialog, messagebox
from pathlib import Path
from ds_messenger import DirectMessenger
from Profile import Profile, DsuFileError
from ds_client import DsuServerError
from LastFM import LastFM
from OpenWeather import OpenWeather


# OW_API = "2571bd229aca5f24a1f48caab22c7bec"
# LFM_API = "f1514e9ac0350e594d7c1acc59adb772"


class Body(tk.Frame):
    """
    This class build the structure of GUI frame with a
    Treeview frame, and two regular Frame
    """
    def __init__(self, root, recipient_selected_callback=None):
        tk.Frame.__init__(self, root)
        self.root = root
        self._contacts = [str]
        self._select_callback = recipient_selected_callback
        # After all initialization is complete,
        # call the _draw method to pack the widgets
        # into the Body instance
        self._draw()

    def node_select(self, event):
        """
        command when selecting a node in Treeview Frame
        """
        try:
            index = int(self.posts_tree.selection()[0])
            entry = self._contacts[index]
            if self._select_callback is not None:
                self._select_callback(entry)
        except IndexError:
            pass

    def insert_contact(self, contact: str):
        """
        insert a contact to Treeview Frame
        """
        self._contacts.append(contact)
        tree_id = len(self._contacts) - 1
        self._insert_contact_tree(tree_id, contact)

    def change_contact_color(self, contact: str, color: str):
        """
        change color of contact that exist in Treeview Frame
        """
        self.posts_tree.tag_configure('black_text', foreground='black')
        self.posts_tree.tag_configure('red_text', foreground='red')
        try:
            index = self._contacts.index(contact)
            tree_id = str(index)
            if self.posts_tree.exists(tree_id):
                self.posts_tree.item(tree_id, tags = (color,))
        except ValueError:
            print("Contact not found")

    def check_contact(self, contact: str):
        """
        check is a string contact is in Treeview Frame
        return a Boolean as response
        """
        if contact in self._contacts:
            return True
        return False

    def _insert_contact_tree(self, tree_id, contact: str):
        """
        insert a contact to Treeview Frame
        """
        if len(contact) > 25:
            entry = contact[:24] + "..."
        else:
            entry = contact
        self.posts_tree.insert('', tree_id, tree_id, text=entry)

    def remove_contact_tree(self, contact: str):
        """
        remove a contact in Treeview Frame
        """
        tree_id = self._contacts.index(contact)
        self._contacts.remove(contact)
        self.posts_tree.delete(tree_id)
        self.set_message_entry("")

    def clear_contact_tree(self):
        """
        delete all contact in Treeview Frame
        """
        self._contacts = [str]
        for item in self.posts_tree.get_children():
            self.posts_tree.delete(item)

    def insert_user_message(self, message: str):
        """
        insert message of user in message Frame
        """
        self.entry_editor.insert(tk.END, message + '\n', 'entry-right')

    def insert_contact_message(self, message: str):
        """
        insert message of contact in message Frame
        """
        self.entry_editor.insert(tk.END, message + '\n', 'entry-left')

    def get_text_entry(self) -> str:
        """
        get user entry in editor Frame
        """
        return self.message_editor.get('1.0', 'end').rstrip()

    def set_text_entry(self, text: str):
        """
        empty the user entry in editor Frame
        """
        self.message_editor.delete(1.0, tk.END)
        self.message_editor.insert(1.0, text)

    def set_message_entry(self, text: str):
        """
        empty the message in message Frame
        """
        self.entry_editor.delete(1.0, tk.END)
        self.entry_editor.insert(1.0, text)

    def _draw(self):
        posts_frame = tk.Frame(master=self, width=250)
        posts_frame.pack(fill=tk.BOTH, side=tk.LEFT)

        self.posts_tree = ttk.Treeview(posts_frame)
        self.posts_tree.bind("<<TreeviewSelect>>", self.node_select)
        self.posts_tree.pack(fill=tk.BOTH, side=tk.TOP,
                             expand=True, padx=5, pady=5)

        entry_frame = tk.Frame(master=self, bg="")
        entry_frame.pack(fill=tk.BOTH, side=tk.TOP, expand=True)

        editor_frame = tk.Frame(master=entry_frame, bg="red")
        editor_frame.pack(fill=tk.BOTH, side=tk.LEFT, expand=True)

        scroll_frame = tk.Frame(master=entry_frame, bg="blue", width=10)
        scroll_frame.pack(fill=tk.BOTH, side=tk.LEFT, expand=False)

        message_frame = tk.Frame(master=self, bg="yellow")
        message_frame.pack(fill=tk.BOTH, side=tk.TOP, expand=False)

        self.message_editor = tk.Text(message_frame, width=0, height=5)
        self.message_editor.pack(fill=tk.BOTH, side=tk.LEFT,
                                 expand=True, padx=0, pady=0)

        self.entry_editor = tk.Text(editor_frame, width=0, height=5)
        self.entry_editor.tag_configure('entry-right', justify='right')
        self.entry_editor.tag_configure('entry-left', justify='left')
        self.entry_editor.pack(fill=tk.BOTH, side=tk.LEFT,
                               expand=True, padx=0, pady=0)

        entry_editor_scrollbar = tk.Scrollbar(master=scroll_frame,
                                              command=self.entry_editor.yview)
        self.entry_editor['yscrollcommand'] = entry_editor_scrollbar.set
        entry_editor_scrollbar.pack(fill=tk.Y, side=tk.LEFT,
                                    expand=False, padx=0, pady=0)


class Footer(tk.Frame):
    """
    This class build the structure and command for buttons
    in GUI
    """
    def __init__(self, root, send_callback=None, add_user_callback=None):
        tk.Frame.__init__(self, root)
        self.root = root
        self._send_callback = send_callback
        self._add_user_callback = add_user_callback
        self.display_text = "Please Open or Configure User Profile"
        self._draw()

    def send_click(self):
        """
        the command of Send button
        """
        if self._send_callback is not None:
            self._send_callback()

    def add_user_click(self):
        """
        the command of Add User button
        """
        if self._add_user_callback is not None:
            self._add_user_callback()

    def change_display_text(self, message: str):
        """
        the command to change text displayed in the corner
        """
        self.display_text = message
        self.footer_label.configure(text=self.display_text)

    def display_message(self, message: str, color: str):
        """
        the command to temporarily change text displayed in the corner
        """
        self.footer_label.configure(text=message, fg=color)
        self.root.after(3000, lambda:
                        self.footer_label.configure(text=self.display_text,
                                                    fg="black"))

    def _draw(self):
        save_button = tk.Button(master=self, text="Send", width=20)
        save_button.configure(command=self.send_click)
        # You must implement this.
        # Here you must configure the button to bind its click to
        # the send_click() function.
        save_button.pack(fill=tk.BOTH, side=tk.RIGHT, padx=5, pady=5)

        add_user_button = tk.Button(master=self, text="Add Contact", width=20)
        add_user_button.configure(command=self.add_user_click)
        add_user_button.pack(fill=tk.BOTH, side=tk.RIGHT, padx=5, pady=5)

        self.footer_label = tk.Label(master=self, text=self.display_text)

        self.footer_label.pack(fill=tk.BOTH, side=tk.LEFT, padx=5)


class NewContactDialog(tk.simpledialog.Dialog):
    """
    This class contribute a dialog box for configure DSU profile
    """
    def __init__(self, root, title=None, user=None, pwd=None, server=None):
        self.root = root
        self.server = server
        self.user = user
        self.pwd = pwd
        super().__init__(root, title)

    def body(self, master):
        self.server_label = tk.Label(master, width=30,
                                     text="DS Server Address")
        self.server_label.pack()
        self.server_entry = tk.Entry(master, width=30)
        self.server_entry.insert(tk.END, self.server or "")
        self.server_entry.pack()

        self.username_label = tk.Label(master, width=30, text="Username")
        self.username_label.pack()
        self.username_entry = tk.Entry(master, width=30)
        self.username_entry.insert(tk.END, self.user or "")
        self.username_entry.pack()

        self.password_label = tk.Label(master, width=30, text="Password")
        self.password_label.pack()
        self.password_entry = tk.Entry(master, width=30)
        self.password_entry.insert(tk.END, self.pwd or "")
        self.password_entry['show'] = '*'
        self.password_entry.pack()

    def apply(self):
        self.user = self.username_entry.get()
        self.pwd = self.password_entry.get()
        self.server = self.server_entry.get()


class MainApp(tk.Frame):
    """
    This class is the main part that instantiate Body and Footer
    and provides basic methods for GUI to work
    """
    def __init__(self, root):
        tk.Frame.__init__(self, root)
        self.root = root
        self.username = None
        self.password = None
        self.server = None
        self.recipient = None
        self.direct_messenger = None
        self.filepath = None
        self.profile = None

        # After all initialization is complete,
        # call the _draw method to pack the widgets
        # into the root frame
        self._draw()

    def send_message(self):
        """
        This method send a message to selected contact in
        Treeview frame
        """
        if self.recipient is None:
            self.footer.display_message("Please select a contact", "red")
        elif isinstance(self.direct_messenger, DirectMessenger):
            message = self.body.get_text_entry()
            # if "@lastfm" in message:
            #     last_fm = LastFM()
            #     last_fm.set_apikey(LFM_API)
            #     last_fm.load_data()
            #     message = last_fm.transclude(message)
            # elif "@" in message:
            #     open_weather = OpenWeather()
            #     open_weather.set_apikey(OW_API)
            #     open_weather.load_data()
            #     message = open_weather.transclude(message)
            self.profile.save_s_message(message, self.recipient)
            self.profile.save_profile(self.filepath)
            self.direct_messenger.send(message=message,
                                       recipient=self.recipient)
            self.publish(message)
            self.body.set_text_entry("")
        else:
            self.footer.display_message("No Profile Loaded Yet", "red")

    def add_contact(self):
        """
        add a contact based on input in the given simpledialog
        entry box
        """
        # You must implement this!
        # Hint: check how to use tk.simpledialog.askstring to retrieve
        # the name of the new contact, and then use one of the body
        # methods to add the contact to your contact list
        if isinstance(self.direct_messenger, DirectMessenger):
            new_contact_entry = simpledialog.askstring("Add contact",
                                                       "Input new contact:",
                                                       parent=self.root)
            if (new_contact_entry is not None and
                    not new_contact_entry.isspace()):
                if not self.body.check_contact(new_contact_entry):
                    self.body.insert_contact(new_contact_entry)
                    self.profile.friend.append(new_contact_entry)
                else:
                    self.footer.display_message("Can't "
                                                "Add Repeat Contact", "red")

    def remove_contact(self):
        """
        remove a selected contact in Treeview frame
        """
        if self.recipient is None:
            pass
        else:
            self.body.remove_contact_tree(self.recipient)

    def recipient_selected(self, recipient):
        """
        load message in DSU profile when select a node in
        Treeview frame
        """
        self.footer.change_display_text("Ready.")
        self.body.change_contact_color(recipient, "black_text")
        self.recipient = recipient
        raw_message_list = []
        message_list = []
        r_message = self.profile.r_message
        s_message = self.profile.s_message
        self.body.set_message_entry("")
        for key, message in r_message.items():
            if key == self.recipient:
                raw_message_list += message
        for key, message in s_message.items():
            if key == self.recipient:
                raw_message_list += message

        while len(raw_message_list) > 0:
            max_timestamp = 0
            message = None
            for messages in raw_message_list:
                timestamp = float(messages['timestamp'])
                if timestamp > max_timestamp:
                    max_timestamp = int(timestamp)
                    message = messages
            message_list.append(message)
            raw_message_list.remove(message)

        message_list.reverse()
        for message in message_list:
            if message in r_message[recipient]:
                self.body.insert_contact_message(message['entry'])
            elif message in s_message[recipient]:
                self.body.insert_user_message(message['entry'])

    def configure_server(self):
        """
        instantiate NewContactDialog class and get username, passsword
        and server address from dialog box, then store the configuration
        in a dsu file with given path
        """
        try:
            ud = NewContactDialog(self.root, "Configure Account",
                                  self.username, self.password, self.server)
            self.server, self.username, self.password = ud.server, ud.user, ud.pwd

            if (self.username is None or self.password
                    is None or self.server is None):
                pass
            else:
                self.direct_messenger = DirectMessenger(dsuserver=self.server,
                                                        username=self.username,
                                                        password=self.password)
                if self.filepath is None:
                    if self._profile_creator("Configure Account"):
                        pass
                    else:
                        raise DsuFileError
                # call retrieve_all() if local data is lost
                if (self.profile.s_message == {}
                        and self.profile.r_message == {}
                        and self.profile.friend == []):
                    self_dmsg_list, other_dmsg_list = self.direct_messenger.retrieve_all()
                    self.profile.save_s_message_list(self_dmsg_list)
                    self.profile.save_r_message(other_dmsg_list)

                self.profile.save_profile(self.filepath)
                self.footer.display_message("Ready.", "green")
                self.footer.change_display_text("Ready.")
                for friends in self.profile.friend:
                    self.body.insert_contact(friends)
        except KeyError:
            if self.username == "":
                messagebox.showwarning(title="Username Can't Be Empty",
                                       message="Username Can't Be Empty")
            elif self.password == "":
                messagebox.showwarning(title="Password Can't Be Empty",
                                       message="Password Can't Be Empty")
            else:
                messagebox.showwarning(title="Invalid Username or Password",
                                       message="Invalid Username or Password")
            self.username = None
            self.password = None
            self.server = None

        except DsuServerError:
            if self.server == "":
                messagebox.showwarning(title="Server Address Can't Be Empty",
                                       message="Server Address Can't Be Empty")
            else:
                messagebox.showwarning(title="Invalid DS Server Address",
                                       message="Invalid DS Server Address")
            self.username = None
            self.password = None
            self.server = None

        except DsuFileError:
            messagebox.showwarning(title = "Invalid File Type",
                                   message = "extension must be .dsu")
            self.username, self.password, self.server = None, None, None
            self.direct_messenger = None
            self.filepath = None
            self.footer.change_display_text("Please Open or "
                                            "Configure User Profile")

    def publish(self, message: str):
        """
        show the message send by user on editor Frame
        """
        self.body.insert_user_message(message)

    def check_new(self):
        """
        check new message send by other by request to server
        if there is new message by new contact, add the
        contact automatically
        """
        try:
            if (self.username is None or self.password is None
                    or self.server is None or self.direct_messenger is None):
                self.after(2000, self.check_new)
            else:
                message_list = self.direct_messenger.retrieve_new()
                for message in message_list:
                    if message_list:
                        self.footer.display_message("New message", "green")
                        self.footer.change_display_text("New message")
                    if message.recipient not in self.profile.friend:
                        self.body.insert_contact(message.recipient)
                    self.body.change_contact_color(message.recipient,
                                                   "red_text")
                self.profile.save_r_message(message_list)
                self.after(2000, self.check_new)
        except AttributeError:
            self.after(2000, self.check_new)

    def create_profile(self):
        """
        Create a DSU profile with NewContactDialog class
        """
        if self._profile_creator(title = "Configure Profile"):
            self.direct_messenger = DirectMessenger(dsuserver = self.server,
                                                    username = self.username,
                                                    password = self.password)
            # call retrieve_all() if local data is lost
            if (self.profile.s_message == {}
                    and self.profile.r_message == {}
                    and self.profile.friend == []):
                print("retrieving all")
                self_dmsg_list, other_dmsg_list = self.direct_messenger.retrieve_all()
                self.profile.save_s_message_list(self_dmsg_list)
                self.profile.save_r_message(other_dmsg_list)
                print("all message retrieved")

            self.profile.save_profile(self.filepath)
            self.footer.display_message("Ready.", "green")
            self.footer.change_display_text("Ready.")
            for friends in self.profile.friend:
                self.body.insert_contact(friends)
        else:
            messagebox.showwarning(title="Invalid File Type",
                                   message="extension must be .dsu")

    def _profile_creator(self, title: str) -> bool:
        self.filepath = filedialog.asksaveasfilename()
        if Path(self.filepath).suffix == "":
            self.filepath += ".dsu"
        if Path(self.filepath).suffix == ".dsu":
            Path(self.filepath).touch()
            if (self.username is None and self.password
                    is None and self.server is None):
                ud = NewContactDialog(self.root, title,
                                      self.username, self.password,
                                      self.server)
                self.server, self.username, self.password = ud.server, ud.user, ud.pwd
            self.profile = Profile(dsuserver = self.server,
                                   username = self.username,
                                   password = self.password)
            return True
        return False

    def load_profile(self):
        """
        load content from a DSU profile with selected path
        """
        try:
            self.close_profile()
            self.filepath = filedialog.askopenfilename()

            self.profile = Profile()
            self.profile.load_profile(self.filepath)
            self.username = self.profile.username
            self.password = self.profile.password
            self.server = self.profile.dsuserver
            self.direct_messenger = DirectMessenger(dsuserver=self.server,
                                                    username=self.username,
                                                    password=self.password)
            self.footer.display_message("Ready.", "green")
            self.footer.change_display_text("Ready.")
            for friends in self.profile.friend:
                self.body.insert_contact(friends)
        except DsuFileError:
            if self.filepath == "":
                pass
            else:
                self.username = None
                self.password = None
                self.server = None
                messagebox.showwarning(title="Invalid File Type",
                                       message="not a dsu file")
        except DsuServerError:
            self.username = None
            self.password = None
            self.server = None
            messagebox.showwarning(message="Error occurred when "
                                   "connecting to the Server")

    def close_profile(self):
        """
        reset username, password, and server
        save current profile to DSU profile by given path
        """
        try:
            if (self.username is None and self.password
                    is None and self.server is None):
                pass
            else:
                if messagebox.showwarning(title="Close Profile",
                                          message="Really Close?"):
                    if not isinstance(self.profile, Profile):
                        if self._profile_creator(title = "Configure Profile"):
                            pass
                        else:
                            messagebox.showwarning(title = "Invalid File Type",
                                                   message = "extension must be .dsu")
                            raise DsuFileError
                    self.profile.save_profile(self.filepath)
                    self.body.set_message_entry("")
                    self.body.set_text_entry("")
                    self.body.clear_contact_tree()
                    self.username, self.password, self.server = None, None, None
                    self.direct_messenger = None
                    self.footer.change_display_text("Please Open or "
                                                    "Configure User Profile")
        except DsuFileError:
            print("File closing process failed")

    def _draw(self):
        # Build a menu and add it to the root frame.
        menu_bar = tk.Menu(self.root)
        self.root['menu'] = menu_bar
        menu_file = tk.Menu(menu_bar)

        menu_bar.add_cascade(menu=menu_file, label='File')
        menu_file.add_command(label='New', command=self.create_profile)
        menu_file.add_command(label='Open...', command=self.load_profile)
        menu_file.add_command(label='Close', command=self.close_profile)

        settings_file = tk.Menu(menu_bar)
        menu_bar.add_cascade(menu=settings_file, label='Settings')
        settings_file.add_command(label='Add Contact',
                                  command=self.add_contact)
        settings_file.add_command(label='Remove Contact',
                                  command=self.remove_contact)
        settings_file.add_command(label='Configure User Profile',
                                  command=self.configure_server)

        # The Body and Footer classes must be initialized and
        # packed into the root window.
        self.body = Body(self.root,
                         recipient_selected_callback=self.recipient_selected)
        self.body.pack(fill=tk.BOTH, side=tk.TOP, expand=True)
        self.footer = Footer(self.root, send_callback=self.send_message,
                             add_user_callback=self.add_contact)
        self.footer.pack(fill=tk.BOTH, side=tk.BOTTOM)
