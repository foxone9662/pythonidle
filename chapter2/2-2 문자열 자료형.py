# 인덱싱 슬라이싱
a= 'Life is too short you need python'

b=a[0]+a[1]+a[2]+a[3]
print(b)
print(a[0:4])
print(a[:10:-1])


c="20230331Rainy"

year=c[:4]
day=c[4:8]
weather=c[8:13]

print("year is:", year)
print("day is:", day)
print("weather is:", weather)


# 포매팅

print("I eat %d apples." % 3)
print("I eat %s apples." % "seven")

number=9
print("I eat %d people" % number)

number=30
day="four"
print("I ate %d apples. so i was sick for %s days."% (number,day))

print("Error is %d%%." % 99)  # %쓰고 싶으면 %%로 써야함


# f 문자열 포매팅

name="신희겸"
age= 21

print(f'나의 이름은 {name}입니다. 나이는 {age}입니다.')


# replace 함수

a="Life is too short"
print(a.replace("Life", "Your leg"))

# split 함수

a="Life is too short"
print(a.split())

a="ㄱ,ㄴ,ㄷ,ㄹ"
print(a.split(","))