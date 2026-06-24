import time
import winsound

myTime=int(input("enter your time in second:"))
for i in range(myTime,0,-1):
    second=i%60
    mint=int((i/60)%60)
    hour=int(i/3600)

    print(f"{hour:02}.{mint:02}.{second:02}")
    time.sleep(1)
print("hello Moibr")
winsound.Beep(1000,800)
winsound.Beep(1000,800)


