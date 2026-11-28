#함수의 기본구조

# def 함수이름(매개변수):
#     수행할 문장1
#     수행할 문장2
#     ...
#     return 반환값


def add(a,b):
    result = a+b
    return result
print(add(12,42))   #a,b는 매개변수// 12,42는 인수


#입력값이 없는 함수

def say():
    return '안농'

print(say())


#출력값이 없는 함수

def add(a,b):
    print("%d, %d의 합은 %d입니다." %(a,b,a+b))

add(1,2)


#입력값도 출력값도 없는 함수

def say():
    print('안농')

say()


#매개변수를 지정하여 호출하기

def sub(a,b):
    result = a-b
    return result

print(sub(a=232,b=231))


#입력값의 수가 미지수일때

# def 함수_이름 (*매개변수):
#     수행할 문장1
#     수행할 문장2
#     ...
#     return 반환값

def add_many(*args):
    result=0
    for i in args:
        result+=i
    return result

print(add_many(1,2,3))


def add_mul(choice, *args):

    if choice == "add":
        result=0
        for i in args:
            result+=i

    elif choice == "mul":
        result=1
        for i in args:
            result*=i

    return result

print(add_mul('add',1,2,3,4,5))
print(add_mul('mul',1,2,3,4,5))


#키워드 매개변수 kwargs

def print_kwargs(**kwargs):
    print(kwargs)
print_kwargs(a=1,b=2,c=3)

def print_kwargs(**kwargs):
    print(kwargs['c'])
print_kwargs(a=1,b=2,c=3)


#return문

def say_nick(nick):
    if nick == "바보":
        return
    print("나의 별명은 %s입니다." % nick)
    
say_nick("Shin")


#매개변수 초깃값 설정하기

def say_myself(name, old, man=True):    #매개변수 초깃값 설정은 맨뒤에!
    print("나의 이름은 %s입니다." % name)
    print("나이는 %d살입니다." % old)

    if man:
        print("남자입니다.")
    else:
        print("여자입니다.")

say_myself("신", 20, True)  #True 생략가능


#함수 안에서 선언한 변수의 효력 범위

def vartest(a):
    a = a + 1

a = 5
vartest(a)
print(a)  # 5
#--------------------------------------------------
def vartest2(a):
    a = a + 1
    return a

a = 5
a = vartest2(a)
print(a)  # 6


#함수 안에서 함수 밖의 변수를 변경하는 방법

#1. return 사용하기

c=1
def vartest0(c):
    c= c+1
    return c

c=vartest0(c)
print(c)


#2. global 명령어 사용하기

p=1
def vartest1():
    global p
    p=p+1

vartest1()
print(p)

    