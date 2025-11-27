# file creation

# # # Create an empty file
# touch file1.txt

# # Create a file with content
# echo "Hello World" > file2.txt

# # Create multiple files at once
# touch file3.txt file4.txt file5.txt



# #file access

# # View file content
# cat file2.txt

# # View first 5 lines
# head -n 5 file2.txt

# # View last 5 lines
# tail -n 5 file2.txt

# # Open file in pager
# less file2.txt



# #file modiffy 

# # Append text to a file
# echo "New Line" >> file2.txt

# # Copy file
# cp file1.txt file1_copy.txt

# # Move / rename file
# mv file1_copy.txt file1_renamed.txt

# # Delete file
# rm file1_renamed.txt



# #file /directory permission

# # Show file details
# ls -l file2.txt

# # Change permissions (read/write/execute)
# chmod 644 file2.txt     # rw-r--r--
# chmod +x file2.txt      # make executable

# # Change owner
# sudo chown user file2.txt

# # Check disk usage
# du -h file2.txt
# df -h





# #directory option 

# # Create a directory
# mkdir mydir

# # Create nested directories
# mkdir -p mydir/subdir1/subdir2

# # List directory contents
# ls
# ls -l      # long listing
# ls -a      # include hidden files

# # Change directory
# cd mydir/subdir1

# # Go back to home
# cd ~

# # Delete directory (recursive)
# rm -r mydir
