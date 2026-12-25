#!/usr/bin/env python3

import subprocess 

result = subprocess.run(["df", "-h"], capture_output=True, text=True)

print(result.stdout)

# it is a simple script that runs the "df -h" command to display disk space usage in a human-readable format. The output is captured and printed to the console.
# the role of the subprocess module is to allow the script to run shell commands and capture their output. 
# The "capture_output=True" argument tells the subprocess to capture the standard output and standard error streams, 
# while "text=True" ensures that the output is returned as a string rather than bytes.