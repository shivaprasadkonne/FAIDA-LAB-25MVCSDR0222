import csv, requests, json

data = [["ID","Name","Python","Java","Maths"],
        [1,"Shiva",85,90,88],
        [2,"Mani",70,75,80],
        [3,"Ravi",55,65,60]]

with open("students.csv","w",newline="") as f:
    csv.writer(f).writerows(data)

users = requests.get("https://jsonplaceholder.typicode.com/users").json()
result = []

with open("students.csv") as f:
    for r in list(csv.DictReader(f)):
        total = int(r["Python"])+int(r["Java"])+int(r["Maths"])
        result.append({"Name":r["Name"],"Total":total,
                       "Grade":"A" if total>=250 else "B" if total>=200 else "C" if total>=150 else "D",
                       "Email":users[int(r["ID"])-1]["email"]})

json.dump(result,open("result.json","w"),indent=4)
print(result)