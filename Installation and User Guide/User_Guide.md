** User Guide PDF Contains All of This Information But With Pictures Alongside it** 

Welcome to Polly the Polling Bot's User Guide!


Group: Project Group 1 – Discord Poll Bot
Group Members: Austin Bousquet, Sebastian Calzada, William Dudley
Course: Process Automation and Shell Scripting CPT-273


Bot Usage:

Polly the Polling Bot is a polling bot for discord, it is intended as a way to get
feedback from a server by posting a user made question alongside the answer
options, and after the poll closes, posting the results anonymously.

Initiating the Bot:
Typing /poll into your message space and pressing enter on Discord will 
initiate the bot.


Inputting Poll Fields:
Two text boxes will appear on your message space, one next to “topic”, and 
one next to “options”. Clicking on the “+ 1 more” option will display the 
duration text box for the poll duration. This is for you to fill out your fields 
for the poll you are starting.
After clicking “+ 1 more” click duration just above the text boxes


Filling out Poll Fields:
Fill out the “topic” box as your intended poll question, and then in the 
"options" box, type each option as you wish it to be displayed, followed by a 
comma ending each option Putting a number of options outside the range of 
2-10 will result in an error, as will not separating options by commas, 
requiring you to start from the beginning. In the “duration” box you must 
enter in seconds how long you want the poll to be, the allowed range is 
between 10 and 86400 seconds. Entering a value out of this range will 
display a message telling you to put a number in range.
* Note: Profanity of any kind and most political words or phrases are not allowed and will result in an 
error


Starting the Poll:
Upon pressing enter the bot will initiate the poll with buttons for each of the 
inputs that were entered. Clicking an option will result in a message that only
you can see that says what you voted for.


After the poll duration chosen is reached, the poll will close and display the 
results, anonymously. The poll results will be displayed exactly where the 
poll was running, it will not appear as a new message, potentially requiring 
some scrolling to find the results if the poll has many participants.


Basic Bot Maintenance and Updating:

Adding Custom Blocked Words:
To add your own custom blocked words that you don’t want users to be able 
to use in a poll question or as one of the poll options, navigate to the bots text
file “CustomProfanity.txt” and type the exact words/phrases you wish to 
block separated by commas and then save the updates to the file.

Next, shut down the bot with the command : “docker compose down”.
Then, relaunch the bot using the command: “docker compose up—build—
force-recreate-d”. This rebuilds the container and launches it in the 
background.


Changing The Discord Token And Server ID:
In order for this bot to work on different servers you must change the token, 
as well as the server ID in the code. To change the token, navigate to the file 
named “.env” and replace the token next to DISCORD_TOKEN = with the 
token for your server and save the file.

Next, to change the Discord Server ID that the bot is using, navigate to the 
main bot python file and scroll down to the area that says “async def 
on_ready():” and look for the “Object(id=” area, this is where you need to 
input your server ID.


