import random

class teacher():
    def __init__(self):
        self.name = "Teacher"


class course:
    def __init__(self):
        self.name = "course"
        self.teacher = "magomed_legenda"
        self.courseNumber = 0

    def courseTeacher(self):
        if self.courseNumber == 1:
            teacher = "Magomed_legenda"
        elif self.courseNumber == 2:
            teacher = "Sergey_legenda"
        elif self.courseNumber == 3:
            teacher = "Adilbek Erikovich"


class student(course):
    def __init__(self):
        self.name = "puk pukich"
        self.grade = None
        self.classesArrived = 0
        self.courseNumber = 0
        self.grades = []
        self.firstCourse = []
        self.secondCourse = []
        self.thirdCourse = []

    def live(self, day):
        day_info = f"учебный день {day} студента"
        print(f"{day_info:=^50}")
        self.dayslived = day

        exam_days = (150, 300, 450, 600, 750, 900, 1050)

        if self.courseNumber == 0:
            self.courseNumber = 1
            print(f"Ученик записался на курс, его приняли. Ученик на курсе {self.courseNumber}.")

        if self.courseNumber >= 1:
            skip = random.randint(1, 20)

            if skip == 1:
                print("ученик решил пропустить лекцию(курс", self.courseNumber, ")")
                print("")
            else:
                print("ученик пошел на лекцию, он получил знания(курс", self.courseNumber, ")")
                print("")
                self.classesArrived += 1

            if self.classesArrived < 100 and day in exam_days:
                print("ученик не сдал экзамен, он отправляется перепроходить курс")
                self.classesArrived = 0

            elif day in exam_days:
                if self.classesArrived >= 145:
                    self.grade = 5
                    self.grades.append(self.grade)
                    print("Оценка 5!")
                elif self.classesArrived > 135:
                    self.grade = 4
                    self.grades.append(self.grade)
                    print("Оценка 4!")
                elif self.classesArrived > 120:
                    self.grade = 3.5
                    self.grades.append(self.grade)
                    print("Оценка 3.5!")
                elif self.classesArrived > 100:
                    self.grade = 3
                    self.grades.append(self.grade)
                    print("Оценка 3!")

                if self.grade is not None and self.grade >= 3 and self.courseNumber == 1 and day == 150:
                    self.courseNumber = 2
                    self.firstCourse.append(self.classesArrived)
                    self.classesArrived = 0
                    print(f"Студент сдал экзамен, он переводится на {self.courseNumber} курс.")

                if self.grade is not None and self.grade >= 3 and self.courseNumber == 2 and day == 300:
                    self.courseNumber = 3
                    self.secondCourse.append(self.classesArrived)
                    self.classesArrived = 0
                    print(f"Студент сдал экзамен, он переводится на {self.courseNumber} курс.")

                if self.grade is not None and self.grade >= 3 and self.courseNumber == 3 and day == 450:
                    self.courseNumber = 4
                    self.thirdCourse.append(self.classesArrived)
                    self.classesArrived = 0
                    print(" ")
                    print("Студент сдал экзамен, он прошел колледж и устроился на хорошую работу, вывод не пропускайте много лекций")




lelele = student()

for day in range(1, 455):
    if lelele.courseNumber == 4:
        print("оценки по курсам", lelele.grades)
        print("посещено пар/лекций в 1 курсе", lelele.firstCourse)
        print("посещено пар/лекций в 2 курсе", lelele.secondCourse)
        print("посещено пар/лекций в 3 курсе", lelele.thirdCourse)
        break
    else:
      lelele.live(day)