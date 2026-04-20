events = []

while True:
    event_name = input("Event Name:")
    people = input("People: ")
    start = int(input("Start Time: "))
    end = int(input("End Time: "))

    old_event_details = [event_name, people, start, end]

    new_people, new_start, new_end = None, None, None

    for event in events:
        old_event_name = event[0]
        old_event_people = event[1]
        old_event_start = event[2]
        old_event_end = event[3]
        
        if start < old_event_end and end > old_event_start and old_event_people == people:
            print("Conflict detected")
            
            new_people = input("Please Input New People")
            new_start = int(input("Please Input New Start Time: "))
            new_end = int(input("Please Input New End Time: "))

        elif new_start < old_event_start and new_end > old_event_end:
            print("Conflict Still Detected! Please input new start and end times: ")

            new_people = input("Please Input New People")
            new_start = int(input("please Input a New Start Time: "))
            new_end = int(input("Please Input New ENd Time: "))

        else:
            events.append([event_name, people, start, end])
            break
    if new_start is not None:
        events.append([event_name, new_people, new_start, new_end])
 