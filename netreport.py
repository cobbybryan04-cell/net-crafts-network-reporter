import subprocess
from datetime import datetime

# Run arp -a and keep its text output
result = subprocess.run(["arp", "-a"], capture_output=True, text=True)
output = result.stdout

# Hide the last number of an IP address
def hide_ip(ip):
    parts = ip.split(".")
    return parts[0] + "." + parts[1] + "." + parts[2] + ".XXX"

# Hide the last three pairs of a MAC address
def hide_mac(mac):
    parts = mac.split("-")
    return "-".join(parts[:3]) + "-XX-XX-XX"

# Collect the report lines in a list
report = []
report.append("Net Crafts - Network Report")
report.append("Date: " + datetime.now().strftime("%Y-%m-%d %H:%M"))
report.append("Devices found (addresses partly hidden):")

count = 0
for line in output.splitlines():
    words = line.split()
    # A real device line has 3 words and its type is "dynamic"
    if len(words) == 3 and words[2] == "dynamic":
        report.append(hide_ip(words[0]) + "  " + hide_mac(words[1]))
        count = count + 1

report.append("Total devices: " + str(count))

# Show the report on screen and save it to a file
text = "\n".join(report)
print(text)

with open("network_report.txt", "w") as f:
    f.write(text)

print("Report saved to network_report.txt")
