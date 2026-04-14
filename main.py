import datetime
class Student:
    def __init__(self, name, age, number, birth):
        if(type(age) == int and type(number) == int):
            self.name = name
            self.age = age
            self.number = number
            self.birth = birth

        else:
            print("입력이 잘못되엇습니다. 나이와 학번이 정수가 맞는지 확인해주세요!")
    def introduce(self):
        print(f"응애 난 애기 {self.name}, {self.age}짤. 선린인고 {self.number}이고 생일은 {self.birth}지ㅎ.")
    def school(self):
        date = datetime.datetime.now()
        weekday=date.weekday()
        if 4>=weekday>=0:
            print("애기는 학교간당..")
        else:
            print("애기 학교 안간당!!")
class Goyoon(Student):
    def __init__(self, name, age, number, birth, thing):
        super().__init__(name,age, number, birth)
        self.thing = thing
    def do_thing(self):
        print(f"애기랑 {self.thing}할 사람 구해염 (つ≧▽≦)つ")
    def cute_goyoon(self):
        print("뀨?>.<")
고윤_선배 = Goyoon("고윤", 18, 20601, "0802", "롤체")
고윤_선배.introduce()
고윤_선배.school()
고윤_선배.do_thing()
고윤_선배.cute_goyoon()
