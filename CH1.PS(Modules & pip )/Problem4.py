import os

# Specify the directory you want to list
directory_path = '/'

# List all files and directories in the specified path
contents = os.listdir(directory_path)

# Print each file and directory name
for item in contents:
    print(item)


#     For Windows Users
# If you want to display the contents of your C drive:

import os

directory_path = 'C:\\'

contents = os.listdir(directory_path)

for item in contents:
    print(item)