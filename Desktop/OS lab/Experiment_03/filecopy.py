
import os

source = "input.txt"
destination = "output.txt"

try:
    fd1 = os.open(source, os.O_RDONLY)
    print("Source file opened successfully")

    fd2 = os.open(destination, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    print("Destination file opened successfully")

    while True:
        
        data = os.read(fd1, 1024)

        if not data:
            break

        os.write(fd2, data)

    print("File copied successfully!")

    os.close(fd1)
    os.close(fd2)
    print("Files closed successfully")

except OSError as e:
    print("File operation error:", e)
