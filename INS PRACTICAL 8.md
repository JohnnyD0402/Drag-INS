INS PRACTICAL 8
Aim

1. To perform Network Scanning using Nmap.

Theory
2. Nmap (Network Mapper) is a network scanning tool used to discover devices and services on a network.
3. It is widely used by network administrators and ethical hackers.
4. Nmap can be used to:
Discover devices on a network
Identify open ports
Detect running services
Identify operating systems
Practical Steps
Step 1: Download Nmap

5. Open a web browser.

6. Go to the website:

https://nmap.org/download

7. Download the Windows installer.

Step 2: Install Nmap

8. Run the downloaded installer.

9. Follow the installation instructions.

10. Install Npcap when prompted.

11. Complete the installation.

Step 3: Open Command Prompt

12. Press Windows + R.

13. Type:
cmd

14. Press Enter.
Nmap Commands

15. List Scan
nmap -sL www.geeksforgeeks.org
Lists targets without scanning them.

16. Ping Scan
nmap -sP www.siesascs.edu.in
Checks which hosts are active.

17. Default Scan
nmap www.siesascs.edu.in
Displays open ports of the target.

18. Version Detection
nmap -sV www.siesascs.edu.in
Shows service name and version.

19. Scan Specific Port
nmap -p 80 www.siesascs.edu.in
Scans only port 80.

20. Scan All Ports
nmap -p 1-65535 www.siesascs.edu.in
Scans all ports.

21. OS Detection
nmap -O www.siesascs.edu.in
Detects the operating system.

22. Scan Top Ports
nmap --top-ports 10 www.siesascs.edu.in
Scans the top 10 common ports.

23. Aggressive Scan
nmap -A www.siesascs.edu.in
Performs OS detection, version detection, and traceroute.

24. Traceroute
nmap --traceroute www.siesascs.edu.in
Shows the network path to the target.

25. Firewall Detection
nmap -sA www.siesascs.edu.in
Checks firewall rules.
Types of Nmap Scans

26. SYN Scan
nmap -sS target
Stealth scan used to detect open ports.

27. ACK Scan
nmap -sA target
Used to detect firewall rules.

28. FIN Scan
nmap -sF target
Detects open ports using FIN packets.

29. XMAS Scan
nmap -sX target
Sends special flagged packets.

30. NULL Scan
nmap -sN target
Sends packets with no flags.
