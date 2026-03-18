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


OW_API = "2571bd229aca5f24a1f48caab22c7bec"
LFM_API = "f1514e9ac0350e594d7c1acc59adb772"


class Body(tk.Frame):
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
        try:
            index = int(self.posts_tree.selection()[0])
            entry = self._contacts[index]
            if self._select_callback is not None:
                self._select_callback(entry)
        except IndexError:
            pass

    def insert_contact(self, contact: str):
        self._contacts.append(contact)
        id = len(self._contacts) - 1
        self._insert_contact_tree(id, contact)

    def check_contact(self, contact: str):
        if contact in self._contacts:
            return True
        else:
            return False

    def _insert_contact_tree(self, id, contact: str):
        if len(contact) > 25:
            entry = contact[:24] + "..."
        else:
            entry = contact
        id = self.posts_tree.insert('', id, id, text=entry)

    def clear_contact_tree(self):
        self._contacts = [str]
        for item in self.posts_tree.get_children():
            self.posts_tree.delete(item)

    def insert_user_message(self, message: str):
        self.entry_editor.insert(1.0, message + '\n', 'entry-right')

    def insert_contact_message(self, message: str):
        self.entry_editor.insert(1.0, message + '\n', 'entry-left')

    def get_text_entry(self) -> str:
        return self.message_editor.get('1.0', 'end').rstrip()

    def set_text_entry(self, text: str):
        self.message_editor.delete(1.0, tk.END)
        self.message_editor.insert(1.0, text)

    def set_message_entry(self, text: str):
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
    def __init__(self, root, send_callback=None, add_user_callback=None):
        tk.Frame.__init__(self, root)
        self.root = root
        self._send_callback = send_callback
        self._add_user_callback = add_user_callback
        self.display_text = "Please Open or Configure User Profile"
        self._draw()

    def send_click(self):
        if self._send_callback is not None:
            self._send_callback()

    def add_user_click(self):
        if self._add_user_callback is not None:
            self._add_user_callback()

    def change_display_text(self, message: str, color: str):
        self.display_text = message
        self.footer_label.configure(text=self.display_text, fg=color)

    def display_message(self, message: str, color: str):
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
    def __init__(self, root, title=None, user=None, pwd=None, server=None):
        self.root = root
        self.server = server
        self.user = user
        self.pwd = pwd
        super().__init__(root, title)

    def body(self, frame):
        self.server_label = tk.Label(frame, width=30, text="DS Server Address")
        self.server_label.pack()
        self.server_entry = tk.Entry(frame, width=30)
        self.server_entry.insert(tk.END, self.server or "")
        self.server_entry.pack()

        self.username_label = tk.Label(frame, width=30, text="Username")
        self.username_label.pack()
        self.username_entry = tk.Entry(frame, width=30)
        self.username_entry.insert(tk.END, self.user or "")
        self.username_entry.pack()

        self.password_label = tk.Label(frame, width=30, text="Password")
        self.password_label.pack()
        self.password_entry = tk.Entry(frame, width=30)
        self.password_entry.insert(tk.END, self.pwd or "")
        self.password_entry['show'] = '*'
        self.password_entry.pack()

    def apply(self):
        self.user = self.username_entry.get()
        self.pwd = self.password_entry.get()
        self.server = self.server_entry.get()


class MainApp(tk.Frame):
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
        # You must implement this!
        if isinstance(self.direct_messenger, DirectMessenger):
            message = self.body.get_text_entry()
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
            self.profile.save_s_message(message, self.recipient)
            self.profile.save_profile(self.filepath)
            self.direct_messenger.send(message=message,
                                       recipient=self.recipient)
            self.publish(message)
            self.body.set_text_entry("")
        else:
            self.footer.display_message("No Profile Loaded Yet", "red")

    def add_contact(self):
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

    def recipient_selected(self, recipient):
        self.footer.change_display_text("Ready.", "black")
        self.recipient = recipient
        raw_message_list = []
        message_list = []
        r_message = self.profile.r_message
        s_message = self.profile.s_message
        self.body.set_message_entry("")
        for recipient, message in r_message.items():
            if recipient == self.recipient:
                raw_message_list += message
        for recipient, message in s_message.items():
            if recipient == self.recipient:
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
        try:
            ud = NewContactDialog(self.root, "Configure Account",
                                  self.username, self.password, self.server)
            self.username = ud.user
            self.password = ud.pwd
            self.server = ud.server
            if (self.username is None or self.password
                    is None or self.server is None):
                pass
            else:
                self.direct_messenger = DirectMessenger(dsuserver=self.server,
                                                        username=self.username,
                                                        password=self.password)
                if self.filepath is None:
                    self.create_profile()
                else:
                    self.profile.save_profile(self.filepath)
                self.footer.display_message("Ready.", "green")
                self.footer.change_display_text("Ready.", "black")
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

    def publish(self, message: str):
        self.body.insert_user_message(message)

    def check_new(self):
        # You must implement this!
        try:
            if (self.username is None or self.password
                    is None or self.server is None):
                self.after(2000, self.check_new)
            else:
                message_list = self.direct_messenger.retrieve_new()
                if message_list != []:
                    self.footer.change_display_text("New message", "green")
                for message in message_list:
                    if message.recipient not in self.profile.friend:
                        self.body.insert_contact(message.recipient)
                self.profile.save_r_message(message_list)
                self.after(2000, self.check_new)
        except AttributeError:
            self.after(2000, self.check_new)

    def create_profile(self):
        self.filepath = filedialog.asksaveasfilename()
        if self.filepath[-4:] == ".dsu":
            Path(self.filepath).touch()
            if (self.username is None and self.password
                    is None and self.server is None):
                ud = NewContactDialog(self.root, "Configure Profile",
                                      self.username, self.password,
                                      self.server)
                self.profile = Profile(dsuserver=ud.server,
                                       username=ud.user,
                                       password=ud.pwd)
                self.profile.save_profile(self.filepath)
            else:
                self.profile = Profile(dsuserver=self.server,
                                       username=self.username,
                                       password=self.password)
                self.profile.save_profile(self.filepath)
        elif self.filepath == "":
            pass
        else:
            messagebox.showwarning(title="Invalid File Type",
                                   message="extension must be .dsu")

    def load_profile(self):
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
            self.footer.change_display_text("Ready.", "black")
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
        if (self.username is None and self.password
                is None and self.server is None):
            pass
        else:
            if messagebox.showwarning(title="Close Profile",
                                      message="Really Close?"):
                self.profile.save_profile(self.filepath)
                self.body.set_message_entry("")
                self.body.set_text_entry("")
                self.body.clear_contact_tree()
                self.username, self.password, self.server = None, None, None
                self.direct_messenger = None
                self.footer.change_display_text("Please Open or"
                                                "Configure User Profile",
                                                "black")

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


if __name__ == "__main__":
    # All Tkinter programs start with a root window. We will name ours 'main'.
    main = tk.Tk()

    # 'title' assigns a text value to the Title Bar area of a window.
    main.title("ICS 32 Distributed Social Messenger")

    # This is just an arbitrary starting point. You can change the value
    # around to see how the starting size of the window changes.
    main.geometry("720x480")

    # adding this option removes some legacy behavior with menus that
    # some modern OSes don't support. If you're curious, feel free to comment
    # out and see how the menu changes.
    main.option_add('*tearOff', False)

    # Initialize the MainApp class, which is the starting point for the
    # widgets used in the program. All of the classes that we use,
    # subclass Tk.Frame, since our root frame is main, we initialize
    # the class with it.
    app = MainApp(main)

    # When update is called, we finalize the states of all widgets that
    # have been configured within the root frame. Here, update ensures that
    # we get an accurate width and height reading based on the types of widgets
    # we have used. minsize prevents the root window from resizing too small.
    # Feel free to comment it out and see how the resizing
    # behavior of the window changes.
    main.update()
    main.minsize(main.winfo_width(), main.winfo_height())
    id = main.after(2000, app.check_new)
    print(id)
    # And finally, start up the event loop for the program (you can find
    # more on this in lectures of week 9 and 10).
    main.mainloop()
