#!/usr/bin/env python3

import os
import sys

if len(sys.argv) < 2:
	print("Usage: filecheck.py <filename>")
	sys.exit(1)

filename = sys.argv[1]

if os.path.isfile(filename):
	print("File exists")
else:
	print("File does not exist")
 
 # Explanation: This script checks if a specified file exists in the filesystem.
 # It takes a filename as a command-line argument and uses the os.path.isfile() function to determine if the file exists. 
 # If the file exists, it prints "File exists"; otherwise, it prints "File does not exist". 
 # The script also includes a usage message if no filename is provided.
