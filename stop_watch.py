import time

def stoptime():
    n=int(input("Enter your time in seconds:"))

    for i in range(n,-1,-1):
        s=i%60
        m=int(i/60)%60
        h=int(i/3600)
        print(f"{h:02}:{m:02}:{s:02}",end="\r")
        time.sleep(1)
    print("Done!!!")

if __name__=="__main__":
    stoptime()
