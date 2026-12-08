import random
import time

swearboard0 = ["Jävla", "Helvetes", "Dumma", "Korkade", "Satans", "Fans", "Din jävla", "Korkade jävla", "Helvetes jävla", "Fucking", "Tröga", "Tröga jävla", "Fittiga", "Fittiga jävla"]
swearboard1 = ["fitt", "skit", "jävel", "satans", "hor", "CP-", "kuk", "röv", "idiot", "helvetes", "arsel", "gubb", "äckel", "mongo", "troglodyt", "gammel", "ärke", "ung", "snusk", "knull", "snor", "pung"]
swearboard2 = ["jävel", "satan", "hora", "kuk", "fitta", "hål", "unge", "kärring", "idiot", "stövel", "tratt", "gubbe", "röv", "mongo", "skägg", "pajas", "gamling", "sugare", "hummer", "knullare", "moggis", "balle", "penis"]

colors = {
    "red": "\033[91m",
    "green": "\033[92m",
    "yellow": "\033[93m",
    "blue": "\033[94m",
    "purple": "\033[95m",
    "cyan": "\033[96m",
    "white": "\033[97m",
    "orange": "\033[38;5;208m",
    "pink": "\033[38;5;213m",
    "hotpink": "\033[38;5;198m",
    "magenta": "\033[38;5;201m",
    "lime": "\033[38;5;118m",
    "darkgreen": "\033[38;5;22m",
    "teal": "\033[38;5;37m",
    "turquoise": "\033[38;5;45m",
    "skyblue": "\033[38;5;117m",
    "navy": "\033[38;5;17m",
    "gold": "\033[38;5;220m",
    "coral": "\033[38;5;203m",
    "salmon": "\033[38;5;210m",
    "violet": "\033[38;5;135m",
    "indigo": "\033[38;5;54m",
    "lavender": "\033[38;5;183m",
    "brown": "\033[38;5;94m",
    "grey": "\033[38;5;245m",
    "silver": "\033[38;5;250m",
    "black": "\033[30m",
    "default": "\033[0m"
}

color = colors["red"]
random_color_mode = False
speed = 2
gen_counter = 0
export_counter = 0
export_count = 10



print("\n" + "\033[94m" + "========================================")
print("\033[91m" + "                S"+ "\033[38;5;208m" + "w" + "\033[93m" + "e" + "\033[92m" + "S" + "\033[96m" + "w" + "\033[94m" + "e" + "\033[95m" + "a" + "\033[38;5;210m" + "r")
print("\033[93m" + "========================================")


def splash():
    try:
        with open("splashes.txt", "r", encoding="utf-8") as file:
            lines = [line.strip() for line in file if line.strip()]

        if lines:
            print("\033[38;5;245m" + random.choice(lines).rstrip())

        else:
            print("\033[91m" + "splashes.txt is empty!")

    except FileNotFoundError:
        print("\033[91m" + "splashes.txt not found!")

splash()

def generate():
    global color
    while True:
        prefix = random.choice(swearboard0)
        swear1 = random.choice(swearboard1)
        swear2 = random.choice(swearboard2)

        words = [prefix.lower(), swear1.lower(), swear2.lower()]

        if any(
            words[i] in words[j] or words[j] in words[i]
            for i in range(3)
            for j in range(i + 1, 3)
        ):

            continue

        if random_color_mode:
            color = random.choice(list(colors.values()))

        return(prefix + " " + swear1 + swear2 + "!")

def swear():
    global gen_counter
    combo = generate()
    print(color + combo, "\033[0m")
    gen_counter += 1

file_name = "file"
def export():
    global export_counter
    try:
        with open(f"{file_name}.txt", "x", encoding="utf-8") as f:
            f.writelines("SweSwear" + "\n\n")
            for _ in range(int(export_count)):
                f.writelines(generate() + "\n")
                export_counter += 1

            print("\033[93m" f"Created file '{file_name}.txt' with", export_count, "combos!")

    except FileExistsError:
        print("\033[91m" + "File already exists!")

def rickroll():
    time.sleep(1)
    print("\033[91m" + "Never gonna give you up")
    time.sleep(2.1)
    print("\033[38;5;208m" + "Never gonna let you down")
    time.sleep(2.3)
    print("\033[93m" + "Never gonna run around and")
    time.sleep(2.3)
    print("\033[92m" + "Desert you")
    time.sleep(1.8)
    print("\033[96m" + "Never gonna make you cry")
    time.sleep(2.1)
    print("\033[94m" + "Never gonna say goodbye")
    time.sleep(2.4)
    print("\033[95m" + "Never gonna tell a lie")
    time.sleep(2.4)
    print("\033[38;5;210m" + "And hurt you")
    time.sleep(1)

while True:
    command = input("\n" + "\033[0m" + "Type a command or press ENTER: ")
    if command.lower() == "autoswear":
        print("\033[93m" + "AutoSwear activated!")
        time.sleep(1)
        try:
            while True:
                swear()
                time.sleep(speed)
        except KeyboardInterrupt:
            print("\033[93m" + "\n" + "AutoSwear stopped!")

    elif command.lower().startswith("swear "):
        swear_count = 1
        try:
            swear_count = int(command[6:])
            if swear_count <= 0:
                print("\033[91m" + "Can't swear less than once!")
                swear_count = 1
            else:
                for i in range(swear_count):
                    swear()

        except ValueError:
            print("\033[91m" + "Invalid swear count!")


    elif command.lower() in ["swear", ""]:
        swear()

    elif command.lower() == "stats":
        print("\033[93m" "===== SweSwear stats =====")
        print("\033[94m" + "Generated combos:" + "\033[91m", gen_counter)
        print("\033[94m" + "Exported combos:" + "\033[91m", export_counter)

    elif command.lower().startswith("color "):
        color_name = command[6:].lower()

        if color_name == "random":
            random_color_mode = True
            print("\033[93m" + "Random color mode activated!")

        elif color_name in colors:
            random_color_mode = False
            color = colors[color_name]
            print("\033[93m" + "Color changed to", color + color_name + "!")
        else:
            print("\033[91m" + "Unknown color!")

    elif command.lower() == "color":
        print("\033[93m" + "Colors:", "\033[91m" + "red,", "\033[92m" + "green,", "\033[93m" + "yellow,", "\033[94m" + "blue,", "\033[95m" + "purple,", "\033[96m" + "cyan,", "\033[97m" + "white,", "\033[38;5;208m" + "orange,", "\033[38;5;213m" + "pink,", "\033[38;5;198m" + "hotpink,", "\033[38;5;201m" + "magenta,", "\033[38;5;118m" + "lime,", "\033[38;5;22m" + "darkgreen,", "\033[38;5;37m" + "teal,", "\033[38;5;45m" + "turquoise,", "\033[38;5;117m" + "skyblue,", "\033[38;5;17m" + "navy,", "\033[38;5;220m" + "gold,", "\033[38;5;203m" + "coral,", "\033[38;5;210m" + "salmon,", "\033[38;5;135m" + "violet,", "\033[38;5;54m" + "indigo,", "\033[38;5;183m" + "lavender,", "\033[38;5;94m" + "brown,", "\033[38;5;245m" + "grey,", "\033[38;5;250m" + "silver,", "\033[30m" + "black,", "\033[0m" + "default,", "\033[91m" + "r" + "\033[38;5;208m" + "a" + "\033[93m" + "n" + "\033[92m" + "d" + "\033[96m" + "\033[94m" "o" + "\033[95m" + "m!")

    elif command.lower().startswith("speed "):
        try:
            speed = float(command[6:])

            if speed <= 0:
                print("\033[91m" + "AutoSwear speed must be greater than 0!")
                speed = 2

            else:
                print("\033[93m" + f"AutoSwear speed set to {speed} seconds!")

        except ValueError:
            print("\033[91m" + "Invalid speed!")

    elif command.lower() == "speed":
        print("\033[91m" + "AutoSwear speed must be specified!")

    elif command.lower() == "help":
        print("""Commands:
swear [swear count] - prints swear combos
autoswear - swears automatically
color [color] - changes color
speed [seconds] - changes AutoSwear speed
export [file name] [combo count] - creates a file with combos
stats - displays statistics
splash [splash count] - displays random splash texts
help - lists all commands
""")

    elif command.lower() == "export" or command.lower().startswith("export "):
        parts = command.split()

        if len(parts) < 2:
            print("\033[91m" + "Invalid export command!")

        else:
            file_name = parts[1] if len(parts) > 1 else None

            try:
                export_count = int(parts[2]) if len(parts) > 2 else 10

                if export_count <= 0:
                    print("\033[91m" + "Can't export less than 1 combo!")
                    export_count = 10

                else:
                    export()

            except ValueError:
                print("\033[91m" + "Invalid combo count!")

    elif command.lower() == "export":
        export()

    elif command.lower().startswith("splash "):
        splash_count = 1
        try:
            splash_count = int(command[7:])
            if splash_count <= 0:
                print("\033[91m" + "Can't display less than 1 splash text!")
                splash_count = 1
            else:
                for i in range(splash_count):
                    splash()

        except ValueError:
            print("\033[91m" + "Invalid splash count!")

    elif command.lower() == "splash":
        splash()

    elif command.lower() == "gubbjävel":
        rickroll()

    else:
        print("\033[91m" + "Unknown command:", command + "!")
