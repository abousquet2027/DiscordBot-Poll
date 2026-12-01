Polly the Polling Discord Bot  
Installation Instructions

**Instructions for discord setup:**

Step 1\. You will need to have access to the administrative privileges to the server and have access to the developer portal of discord. Go to the developer portal of discord   
[https\://discord.com/developers/home](https://discord.com/developers/home)

Step 2\. Login to discord using your credentials tied to the discord server.

Step 3\. Go to the Applications tab on the left side of the screen

Step 4\. Click the New Application on the top right of the screen

Step 5\. Name the bot and click create

Step 6\. Once created click on the Oath2 button and scroll down and select the application.commands option

Step 7\. At the bottom of this page click the copy url button and paste the url into your browsers address bar and hit enter.

Step 8\. This will launch Discord and click authorize to install the bot into your discord server.

Step 9\. Go back to the Discord developer portal and click on the Bot button.

Step 10\. Click the reset token button and it will prompt you to put your credentials in again. Copy the token displayed. \*(NOTE this token will only be displayed for a short time so I would recommend recording it somewhere safe for now)\*

Step 11\. Go back to the Discord server and right click on your server icon and go the bottom of the menu and record your Discord server ID with your token ID.

Step 12\. Go to the folder you have placed your bot into and look for the env file. Open the env file with a text editor (notepad for Windows and nano (sudo nano .env) with Linux.

Step 13\. Copy the token from earlier into the file after the \= sign, save the file and exit the editor

Step 14\. In the folder for the bot edit the script with either notepad on Windows or nano with Linux. On or about line 216 at the time of this instruction manual is a variable called guild. Edit the discord.Object(ID=YOUR SERVER ID HERE) with the server id recorded earlier. 

Step 15\. Following the Docker installation instructions, build and launch the bot container.

**Bot installation on computer/server running the bot:**  
Software Requirements: Linux 26.10 Operating System or Windows 11 with WSL installed  
Docker Compose installed

Step 1: Copy all files to the folder in which you want the bot to live and run.

Step 2(Linux): If launching from Linux install Docker Compose with the CLI command:  
	Sudo apt-get install docker-compose plugin (if you have docker installed already, if not install docker first) More help can be found here: [https\://docs.docker.com/compose/install/](https://docs.docker.com/compose/install/)

Step 2(Windows): Open powershell with administrative privileges and run the command:  
	Wsl –install –web-download (\*note that is dash dash in front of install \- \-)  
	This will install the Windows Subsystem for Linux or WSL into Windows.  
	From there download from the internet docker for windows from:   
[https\://docs.docker.com/compose/install/](https://docs.docker.com/compose/install/)  
And install docker.

Step 3: From the folder you copied all the installation files to for Polly the Polling Discord Bot, run the command:  
	docker compose up –build \-d  
	This will build the container and launch it in the background.

Useful commands:

docker compose stats   \-    This will show the amount of ram and cpu usage the container is using

docker compose logs    \-    This will show the logs from the container running for troubleshooting the script

docker compose up     \-    This will start the container

docker compose down    \-    This will stop the container

docker compose up –build –force-recreate \-d      \-        This will rebuild the container and force any changes to the script to be built.

