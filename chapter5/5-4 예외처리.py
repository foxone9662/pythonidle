#오류가 발생했을 때 어떻게 할지 정하는 것

try:
    4/0
except ZeroDivisionError as e:
    print(e)


#try-finally 구문
try:
    f=open('foo txt','w')

finally:
    f.close()


#여러가지 오류

try:
    a=[1,2]
    print(a[3])
    4/0
except ZeroDivisionError:
    print("0으로 나눌수 없습니다.")
except IndexError:
    print("인덱싱 할 수 없습니다.")


#한번에 튜플로 묶기

try:
   a=[1,2]
   print(a[3])
   4/0
except (ZeroDivisionError,IndexError) as e:
    print(e)


#trt-else 문

try:
    age=int(input('나이를 입력하시오: '))
except:
    print('나이가 정확하지 않군요')

else:
    if age<=18:
        print('미성년자는 출입금지입니다.')
    else:
        print('환영합니다')


#일부러 오류 발생시키기
class Bird:
    def fly(self):
        raise NotImplementedError
    
class Eagle(Bird):
    def fly(self):
        print('오류 안내려고 작정을 했구나')

eagle=Eagle()
eagle.fly()