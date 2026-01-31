🚀 SYNTECXHUB Email Sender Bot
This is a professional Python tool designed to send personalized emails and attachments to multiple people at once. It is built to be secure, reliable, and easy to manage.

🏗️ How the Project is Organized
The project is split into four simple parts so you don't have to change the code every time you want to send a new email.

1. Sender_detail.py (Your Settings)
What it does: Stores your Gmail address and your 16-character App Password.
Why it’s here: This keeps your login details in a separate file so they stay private and safe.

2. receipents.csv (Your Contact List)
What it does: A simple list of names and email addresses.
Format: Just two columns: name and email.

3. Receipents.py (The Filter)
What it does: This module reads your contact list. It lets you choose whether to send an email to everyone or just a few specific people by typing their names.

4. Email_Sender_Bot.py (The Main Script)
What it does: This is the "Engine" that does the actual work.

Personalization: It replaces [name] in your message with the person's real name.
Safety: It waits 2 seconds between emails so Google doesn't think you are a spammer.
Reliability: If the internet drops for a second, it will try to send the email again up to 3 times before giving up.

🛠️ Built-in Tools Used
The bot uses standard Python tools that come pre-installed. You don't need to download extra libraries.
smtplib: Connects securely to Google’s mail servers.
email.message: Helps create the email and attach files correctly.
csv: Reads your contact list.
logging: Writes a report to bot_history.log so you have a record of every email sent.
time: Handles the pauses and the retry timing.

🚀 How to Use It
Prepare your list: Update receipents.csv with your names and emails.
Open your terminal: Go to your project folder: cd "your email sender bot file address"
Run the script: python Email_Sender_Bot.py

Follow the prompts: * Choose your recipients.
Drag in an attachment if you have one.
Type your Subject and Message.
Press Ctrl+Z (on Windows) or Ctrl+D (on Mac) to send, then Enter.

📊 Checking Results
After the script finishes, look at the terminal. It will tell you exactly how many emails were successful and if any failed. You can also check bot_history.log anytime to see a timestamped record of your work.
