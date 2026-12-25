#!/usr/bin/env python3

import subprocess 

try:
    result = subprocess.run(
        ["df", "-h"], 
        capture_output=True, 
        text=True
    )
    print(result.stdout)
except subprocess.CalledProcessError as e:
    print(f"An error occurred while executing the command: {e}")

# explanation: The script uses the subprocess.run() function to execute the "df -h" command, which displays disk space usage in a human-readable format. 
# The output of the command is captured and printed to the console. If an error occurs while executing the command, it is caught and an error message is printed.