
import os

print("Process System Calls")

pid = os.fork()

if pid == 0:
    print("Child Process")
    print("Child PID:", os.getpid())
    print("Parent PID:", os.getppid())

    os.execlp("echo", "echo", "Child executed using exec()")

else:
    print("Parent Process")
    print("Parent PID:", os.getpid())
    print("Child PID:", pid)

    os.wait()
    print("Parent: Child process completed using wait()")
