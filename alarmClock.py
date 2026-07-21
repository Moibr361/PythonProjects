import time
import datetime
import winsound

def alarmClock(alarmtime):

    if len(alarmtime) == 8 and alarmtime[2] == ":" and alarmtime[5] == ":":
        hour = alarmtime[:2]
        minute = alarmtime[3:5]
        second = alarmtime[6:]

        if hour.isdigit() and minute.isdigit() and second.isdigit():

            hour = int(hour)
            minute = int(minute)
            second = int(second)

            if 0 <= hour <= 23 and 0 <= minute <= 59 and 0<= second <= 59:
                isRunning=True
                while isRunning:
                    currentTime=datetime.datetime.now().strftime("%H:%M:%S")
                    print(currentTime)

                    if currentTime == alarmtime:
                        print("WAKE UP!")
                        winsound.Beep(1000, 800)
                        winsound.Beep(1000, 800)
                        isRunning=False

                    time.sleep(1)
            else:
                print("Hour , Minute or Second is out of range.")

        else:
            print("Hour , Minute and Second must be numbers.")

    else:
        print("Invalid time format.")

currentTime=datetime.datetime.now().strftime("%H:%M:%S")
print(f"time now:{currentTime}")
altime = input("Enter alarm time (HH:MM:SS): ")

alarmClock(altime)
