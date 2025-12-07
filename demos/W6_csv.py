import csv

def reading():
    with open("students.csv")as students:
        csv_reader = csv.reader(students)
        next(csv_reader) #Progress  the lines in CSV
        for row in csv_reader:
            print(f"{row[0]} received marks of {row[2]}, {row[3]}")


def writing():
    with open("students.csv", "a") as s:
        csv_writer = csv.writer(s)
        while True:
            name = input("Enter name: ")
            id = input("Enter ID: ")
            e1 = input("Enter exam 1: ")
            e2 = input("Enter exam 2: ")
            csv.writer.writerrow()