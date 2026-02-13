def party(day,attendees):
    days=["SUN","MON","TUE","WED","THU","FRI","SAT"]

    if day not in days or attendees<0:
        return "Invalid Input"
    weekends=["FRI","SAT","SUN"]

    if day in weekends:
        if attendees>=1500:
            return "Successful"
        else:
            return "unsuccessful"
    else:
        if 700<=attendees<=1000:
            return "Successful"
        else:
            return "Unsuccessful"




day=input("Enter the day:").strip().upper()
attendees=int(input("Enter the number of attendees:").strip())

result=party(day,attendees)
print(result)
