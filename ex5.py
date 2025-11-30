from logging.config import stopListening
from turtledemo.penrose import start

command = ""
started =False

while True:
    user_command = input("<").lower()
    if user_command == "help":
        print("""
        start - to start
        stop - to stop
        quit - to exit
        """)
    elif user_command == "start":
        if started:
            print("Car is already started")
        else:
            started = True
            print("Started")
    elif user_command == "stop":
        if not started:
            print("Car is already stopped")
        else:
            started = False
            print("stopped")
    else:
        break