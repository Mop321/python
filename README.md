What the script does

This is a Python automation script that:

Opens LinkedIn in a browser.

Asks the user to enter their LinkedIn email, password, and search keyword (for example "HR").

Logs in with those details.

Searches LinkedIn for the keyword.

Automatically scrolls through results, finds all “Connect” buttons, and clicks them.

Confirms the connection request (clicks “Send” / “Send without a note”) if a popup appears.

Repeats until there are no more connect buttons.

Why it’s useful

Anyone with basic Python knowledge can run it.

No need to edit the code – the script asks for inputs when it starts.

Saves time compared to manually clicking “Connect” hundreds of times.

⚠️ Important Warnings

Automating LinkedIn actions can get your account restricted if you overuse it.

Don’t hardcode your password in the script – the input() method is safer because the script only asks for it at runtime.
