students = [{
    "Name": "Sumit",
    "Age": 20,
    "Marks": 70
},
{
    "Name": "raj",
    "Age": 22,
    "Marks": 90
}
]


name = {
    "Name": "raj"
}

for s in students:
    for z in s.values():
        for n in name.values():
            if n == z:
                print("yes")
                print(s)
        
