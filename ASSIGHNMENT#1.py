whole=[]
for k in range(0,3):
 id=int(input("Enter id:"))
 list1=[]
 print("Enter attendence for 5 days P for present \n A for absent")
 for i in range(0,5):
  list1.append(input())
 whole.append((id,list1),)
 print(whole)

def  attendance_percentage(whole):
      allper=[]
      for k in whole:
       c=sum(1  for j in k[1] if j.lower()=="p")
       allper.append((c*100)/5)
      return allper
print("Attendance per:",attendance_percentage(whole))

def low_attendance_students(whole, threshold):
   low=[]
   for index,i in enumerate(attendance_percentage(whole)):
     if i<threshold:
        low.append(whole[index][0])
   return low
print(low_attendance_students(whole, 75))

def absentCheck(whole):
    count=[sum(1 for i in whole if i[1][t].lower()=="a")for t in range(0,5)]
    for ind,i in enumerate(count):
      print("Day",ind+1,"Absent:" ,i)
absentCheck(whole)