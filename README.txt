This program is a tool to send direct message to other users through DSU server
The available DSU server address provided by school is clotho.ics.uci.edu

Commands:
File:
    New: Create a new DSU profile
    Open: Open an existing DSU profile
    Close: Reset username, password, and server address. Save current profile to the DSU profile
Setting:
    Add Contact: Add a contact by inserting contact name in given box
    Configure User Profile: Configure a opened DSU profile and save the change

Buttons and Frames on panel:
Left frame: Treeview frame for storing contacts
Up frame: Message frame for showing past messages
Down frame: Editor frame for editing messages
Add Contact button: Add a contact by inserting contact name in given box
Send button: Send message in editor frame to the selected contact
Text in Left Bottom Corner: Show the current status of message system

API call in message:
When the message consist following tags, it will substitute tag by following content from API call:
@weather: today's weather from OpenWeather API
@temperature: today's temperature from OpenWeather API
@coordinate: current coordinate from OpenWeather API
@humidity: today's humidity from OpenWeather API
@city: current city from OpenWeather API
@lastfm: tag of an album from LastFM API

