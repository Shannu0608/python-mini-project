from limits import check_capacity
from errors import LimitExceededError
print("Event Limit Alert System")
participants =[]
try:
    file=open("event.txt",'r')
    lines=file.readlines()
    file.close()
    data =lines[0].strip().split(",")
    event_name=data[0]
    capacity=int(data[1])
    registered=int(data[2])
    for line in lines[1:]:
        if line.strip()!="":
            participants.append(line.strip())
    print("old data loaded from event.txt")
except(FileNotFoundError,IndexError,ValueError):
    event_name = input("enter your event name:")
    capacity = int(input("enter event capacity:"))
    registered =0#initially
def save_data():
    file=open("event.txt","w")
    file.write(event_name+","+str(capacity)+","+str(registered)+"\n")
    for p in participants:
        file.write(p+"\n")
    file.close()
save_data()
        
while True:
    print("1.Register participant")
    print("2.Event details")
    print("3.Available capacity")
    print("4.exit")
    choice =int(input("enter your choice:"))
    remaining=capacity-registered
    if choice ==1:
        try:
                check_capacity(registered,capacity)
                name=input("enter a participant name:")
                participants.append(name)
                registered +=1 
                save_data()
                print("registered successfully")
        except LimitExceededError as e:
            print("error:",e)
    elif choice==2:
        print("Event:",event_name)  
        print("capacity:",capacity)      
        print("registered:",registered)
        print("participants:",participants)
    elif choice==3:
        print("Available capacity:",remaining)
    elif choice==4:
        print("Thank you")  
        break
    else:
        print("Invalid choice")      