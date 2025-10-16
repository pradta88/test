import threading
import requests
import os
import random

# Note: For SOCKS5 support, install: pip install requests[socks]

# Thread-safe counters

lock = threading.Lock()
worked = 0
failed = 0

def tg(username, discriminator, token):
global worked, failed
r = requests.Session()

```
url = "https://discord.com/api/v9/users/@me/relationships"
headers = {
    "accept": "*/*",
    "accept-encoding": "gzip, deflate, br",
    "accept-language": "en-US,en-CH;q=0.9,en-GB;q=0.8",
    "authorization": token,
    "content-length": "0",
    "origin": "https://discord.com",
    "referer": "https://discord.com/channels/@me",
    "sec-fetch-dest": "empty",
    "sec-fetch-mode": "cors",
    "sec-fetch-site": "same-origin",
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) discord/1.0.669 Chrome/91.0.4472.164 Electron/13.6.6 Safari/537.36",
    "x-debug-options": "bugReporterEnabled",
    "x-discord-locale": "hu",
    "x-super-properties": "eyJvcyI6IldpbmRvd3MiLCJicm93c2VyIjoiRGlzY29yZCBDbGllbnQiLCJyZWxlYXNlX2NoYW5uZWwiOiJjYW5hcnkiLCJjbGllbnRfdmVyc2lvbiI6IjEuMC42NjkiLCJvc192ZXJzaW9uIjoiMTAuMC4xOTA0MyIsIm9zX2FyY2giOiJ4NjQiLCJzeXN0ZW1fbG9jYWxlIjoiZW4tVVMiLCJjbGllbnRfYnVpbGRfbnVtYmVyIjoxMzMwOTgsImNsaWVudF9ldmVudF9zb3VyY2UiOm51bGx9"
}

# Build body based on whether discriminator exists
if discriminator:
    body = {"username": username, "discriminator": discriminator}
else:
    body = {"username": username}

proxyb = random.choice(workproxy)

# Auto-detect proxy type and format
if proxyb.startswith('socks5://') or proxyb.startswith('socks4://'):
    proxies = {'http': proxyb, 'https': proxyb}
elif proxyb.startswith('http://') or proxyb.startswith('https://'):
    proxies = {'http': proxyb, 'https': proxyb}
else:
    # If no protocol specified, try as HTTP proxy first
    proxies = {'http': f'http://{proxyb}', 'https': f'http://{proxyb}'}

res = None
try:  
    res = r.post(url, headers=headers, json=body, proxies=proxies, timeout=10)
except Exception as e:
    with lock:
        failed += 1
    return

# Thread-safe counter updates
with lock:
    if res and res.status_code == 204:
        worked += 1
    else:
        failed += 1

os.system(f"title discord.gg/catcha ^| Worked: {worked} ^| Failed: {failed}")
```

os.system(“cls”)

# Load proxies

try:
with open(‘proxies.txt’, ‘r’) as readproxy:
workproxy = [proxy.strip() for proxy in readproxy.readlines() if proxy.strip()]

```
if not workproxy:
    print("Error: No proxies found in proxies.txt")
    input("Press enter to close")
    exit()
```

except FileNotFoundError:
print(“Error: proxies.txt not found”)
input(“Press enter to close”)
exit()

# Load tokens

try:
with open(‘tokens.txt’, ‘r’) as f:
tokens = [token.strip() for token in f.readlines() if token.strip()]

```
if not tokens:
    print("Error: No tokens found in tokens.txt")
    input("Press enter to close")
    exit()
```

except FileNotFoundError:
print(“Error: tokens.txt not found”)
input(“Press enter to close”)
exit()

# Get user input

user = input(“Enter the tag (catcha80#0001 or just username): “).strip()
th = input(“Thread Amount -> “)

# Parse username and discriminator

if “#” in user:
username = user.split(”#”)[0]
discriminator = user.split(”#”)[1]
else:
username = user
discriminator = None

# Start threads

for x in range(int(th)):
token = random.choice(tokens)
threading.Thread(target=tg, args=(username, discriminator, token,)).start()

input(“Press enter to close”)
