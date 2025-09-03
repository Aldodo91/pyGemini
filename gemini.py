
from google import genai
import readline
import subprocess
import os 
import sys
import time

client = genai.Client(api_key="API KEY")

class colors:
   GREEN = '\033[92m'
   RED = '\033[91m'
   CYAN = '\033[96m'
   END = '\033[0m'

title="""
  ________               .__       .__         .__  .__ 
 /  _____/  ____   _____ |__| ____ |__|   ____ |  | |__|
/   \  ____/ __ \ /     \|  |/    \|  | _/ ___\|  | |  |
\    \_\  \  ___/|  Y Y  \  |   |  \  | \  \___|  |_|  |
 \______  /\___  >__|_|  /__|___|  /__|  \___  >____/__|
        \/     \/      \/        \/          \/         


"""


subprocess.run(['clear'])
#print(f"{colors.CYAN}{title}{colors.END}")
for line in title.strip("\n").split("\n"):
    print(f"{colors.CYAN}{line}{colors.END}")
    time.sleep(0.06)




while True:
    try:
        prompt = input("🔷: ")
    except KeyboardInterrupt:
        print(f"{colors.GREEN}\nProgramma terminato{colors.END}")
        sys.exit();
    except EOFError:
        sys.exit()

    try:
        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=prompt,
        )
    except:
        print(f"{colors.RED} __Error__{colors.END}")
        continue

    filename = "out.md"
    with open(filename, 'w') as file:
        file.write("✨ " + response.text)
    subprocess.run(['glow', filename])
    os.remove(filename)
