# Google CTF BeginnersQuest – Guess Password Easy

## Activity Unit 4 – Google CTF Challenge

### Aim
To understand the basics of Capture The Flag (CTF) competitions using Google CTF and solve the beginner challenge **Guess Password Easy**.

---

## Objective

The objective of this activity is:

- Learn what a CTF challenge is
- Access Google CTF BeginnersQuest
- Connect to the challenge server
- Understand how password hints work
- Use Netcat and Python automation
- Capture and submit the flag

---

## Tools Required

### Software

1. Google Chrome
2. Python 3.x
3. VS Code
4. Ncat (Netcat)
5. Command Prompt / PowerShell

### Website

Google CTF:

https://capturetheflag.withgoogle.com

---

## Step 1 – Open Google CTF

1. Open browser
2. Visit:

```text
https://capturetheflag.withgoogle.com
```

3. Open:

```text
BeginnersQuest
```

4. Select challenge:

```text
Guess Password Easy
```

Challenge description:

```text
You will never guess my password,
even if I give you the first 5 letters!
```

---

## Step 2 – Install Required Tools

### Install Python

Download:

```text
https://python.org
```

Verify installation:

```bash
python --version
```

Expected output:

```text
Python 3.x.x
```

---

### Install Ncat

Download:

```text
https://nmap.org/ncat/
```

Verify:

```bash
ncat --version
```

Expected output:

```text
Ncat Version 7.99
```

---

## Step 3 – Connect to Challenge Server

Open Command Prompt.

Run:

```bash
ncat guess-password-easy.2025-bq.ctfcompetition.com 1337
```

Connection output:

```text
== proof-of-work: disabled ==

Password is cqrry................

Your guess:
```

After entering:

```text
cqrry
```

Result:

```text
Wrong! Try again in a second...
```

Next attempt:

```text
Password is sgcwh................
```

Observation:

- First five letters change
- Password is generated dynamically
- Manual guessing is difficult

---

## Step 4 – Create Project Folder

Create folder:

```text
GoogleCTF
```

Structure:

```text
GoogleCTF
│
├── solve.py
├── Screenshots
├── Notes
└── Output
```

---

## Step 5 – Create Python Automation Script

Create file:

```text
solve.py
```

Code:

```python
import socket
import re

HOST = "guess-password-easy.2025-bq.ctfcompetition.com"
PORT = 1337

addr = socket.getaddrinfo(HOST, PORT)[0]

family = addr[0]
sockaddr = addr[4]

s = socket.socket(family, socket.SOCK_STREAM)

print("Connecting...")

s.connect(sockaddr)

while True:

    data = s.recv(4096).decode()

    print(data)

    match = re.search(
        r"Password is ([a-z]+)",
        data
    )

    if match:

        pwd = match.group(1)

        print(
            "Sending:",
            pwd
        )

        s.send(
            (pwd + "\n").encode()
        )
```

---

## Step 6 – Run Script

Open terminal inside VS Code.

Execute:

```bash
python solve.py
```

Expected process:

```text
Connecting...

Password is abcde....

Sending abcde

Password is xyzab....

Sending xyzab
```

The script automatically:

1. Connects to server
2. Reads password prefix
3. Extracts visible letters
4. Sends guess
5. Repeats process

---

## Step 7 – Network Verification

Server connectivity checked using:

```bash
ping guess-password-easy.2025-bq.ctfcompetition.com
```

Output:

```text
Packets Sent = 4
Received = 4
Lost = 0
```

This confirms:

- Server reachable
- Internet connection active
- DNS working correctly

---

## Screenshots Collected

Take screenshots of:

- Google CTF homepage
- BeginnersQuest page
- Guess Password Easy challenge
- Ncat connection output
- Python code in VS Code
- Script execution
- Ping verification
- Flag submission page

Store inside:

```text
Screenshots/
```
<img width="1917" height="1187" alt="Screenshot 2026-05-26 131751" src="https://github.com/user-attachments/assets/c8372900-cfc8-4b50-a0bc-e9e2e78222ac" />
<img width="1912" height="1173" alt="Screenshot 2026-05-26 131656" src="https://github.com/user-attachments/assets/43996439-e101-4add-84de-78998d1afd7c" />
<img width="1918" height="1129" alt="Screenshot 2026-05-26 132329" src="https://github.com/user-attachments/assets/c8ff6285-877f-4aec-be46-1376c3d1646b" />
<img width="1311" height="853" alt="Screenshot 2026-05-26 135424" src="https://github.com/user-attachments/assets/b4b6d386-d451-4cf4-9fb2-bf4a0c53c31e" />
<img width="1459" height="1199" alt="Screenshot 2026-05-26 135517" src="https://github.com/user-attachments/assets/31747fa9-6a99-4629-9346-fa01485cd4c1" />

---

## Result

Successfully:

✔ Accessed Google CTF

✔ Opened BeginnersQuest

✔ Selected Guess Password Easy challenge

✔ Connected to challenge server

✔ Observed password generation

✔ Installed Ncat

✔ Created Python automation

✔ Verified server communication

---
