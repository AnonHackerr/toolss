import os

def menu():
    print("""
.########..#######...#######..##........######...######.
....##....##.....##.##.....##.##.......##....##.##....##
....##....##.....##.##.....##.##.......##.......##......
....##....##.....##.##.....##.##........######...######.
....##....##.....##.##.....##.##.............##.......##
....##....##.....##.##.....##.##.......##....##.##....##
....##.....#######...#######..########..######...######.
========================================
Created By AnonHacker
ONLY FOR TERMUX!
Educational Purpose Only
========================================
00. Install All Tools
1. Install Nmap
2. Install Hydra
3. Install SQLMap
4. Install Metasploit
5. Install ngrok
6. Install Kali Nethunter
7. Install angryFuzzer
8. Install RED_HAWK
9. Install Weeman
10. Install IPGeoLocation
11. Install Cupp
12. Install Instahack
13. Install TwitterSniper
14. Install Ubuntu
15. Install Fedora
16. Install viSQL
17. Install Hash-Buster
18. Install D-TECT
19. Install routersploit
------------------------------------------
99. Exit
==========================================
""")

while True:
    menu()
    what = input("#: ")

    if what == "00":
        print("[+] Installing all tools. This may take time.")
        os.system("pkg update -y")
        os.system("pkg install -y git python python2 wget php nano")
        os.system("pkg install -y nmap hydra")

        os.system("git clone https://github.com/sqlmapproject/sqlmap.git")
        os.system("wget https://Auxilus.github.io/metasploit.sh")
        os.system("bash metasploit.sh")

        os.system("git clone https://github.com/themastersunil/ngrok.git")
        os.system("git clone https://github.com/ihebski/angryFuzzer.git")
        os.system("git clone https://github.com/Tuhinshubhra/RED_HAWK")
        os.system("git clone https://github.com/evait-security/weeman.git")
        os.system("git clone https://github.com/maldevel/IPGeoLocation.git")
        os.system("git clone https://github.com/Mebus/cupp.git")
        os.system("git clone https://github.com/avramit/instahack.git")
        os.system("git clone https://github.com/abdallahelsokary/TwitterSniper.git")
        os.system("git clone https://github.com/blackvkng/viSQL.git")
        os.system("git clone https://github.com/UltimateHackers/Hash-Buster.git")
        os.system("git clone https://github.com/shawarkhanethicalhacker/D-TECT.git")
        os.system("git clone https://github.com/reverse-shell/routersploit.git")

        print("[+] All tools installed successfully")

    elif what == "1":
        os.system("pkg install -y nmap")
        print("[+] Nmap installed")

    elif what == "2":
        os.system("pkg install -y hydra")
        print("[+] Hydra installed")

    elif what == "3":
        os.system("pkg install -y git python2")
        os.system("git clone https://github.com/sqlmapproject/sqlmap.git")
        print("[+] SQLMap installed")

    elif what == "4":
        os.system("wget https://Auxilus.github.io/metasploit.sh")
        os.system("bash metasploit.sh")
        print("[+] Metasploit installed")

    elif what == "5":
        os.system("git clone https://github.com/themastersunil/ngrok.git")
        print("[+] ngrok installed")

    elif what == "6":
        os.system("git clone https://github.com/Hax4us/Nethunter-In-Termux.git")
        print("[+] Kali Nethunter installed")

    elif what == "7":
        os.system("git clone https://github.com/ihebski/angryFuzzer.git")
        print("[+] angryFuzzer installed")

    elif what == "8":
        os.system("git clone https://github.com/Tuhinshubhra/RED_HAWK")
        print("[+] RED_HAWK installed")

    elif what == "9":
        os.system("git clone https://github.com/evait-security/weeman.git")
        print("[+] Weeman installed")

    elif what == "10":
        os.system("git clone https://github.com/maldevel/IPGeoLocation.git")
        print("[+] IPGeoLocation installed")

    elif what == "11":
        os.system("git clone https://github.com/Mebus/cupp.git")
        print("[+] Cupp installed")

    elif what == "12":
        os.system("git clone https://github.com/avramit/instahack.git")
        print("[+] Instahack installed")

    elif what == "13":
        os.system("git clone https://github.com/abdallahelsokary/TwitterSniper.git")
        print("[+] TwitterSniper installed")

    elif what == "14":
        os.system("git clone https://github.com/Neo-Oli/termux-ubuntu.git")
        print("[+] Ubuntu installed")

    elif what == "15":
        os.system("wget https://raw.githubusercontent.com/nmilosev/termux-fedora/master/termux-fedora.sh")
        print("[+] Fedora installed")

    elif what == "16":
        os.system("git clone https://github.com/blackvkng/viSQL.git")
        print("[+] viSQL installed")

    elif what == "17":
        os.system("git clone https://github.com/UltimateHackers/Hash-Buster.git")
        print("[+] Hash-Buster installed")

    elif what == "18":
        os.system("git clone https://github.com/shawarkhanethicalhacker/D-TECT.git")
        print("[+] D-TECT installed")

    elif what == "19":
        os.system("git clone https://github.com/reverse-shell/routersploit.git")
        print("[+] routersploit installed")

    elif what == "99":
        print("Bye.")
        break

    else:
        print("Invalid option")
