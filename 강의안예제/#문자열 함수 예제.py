#문자열 함수 예제  


st="my name is choi"
res=st.split()

print(st)
print(res)



for i in res:
    print(i)

    

for i in res:    
    print(i.capitalize())


for i in res:
    print(i[0])

alpha=input("문자열 입력:")



for i in alpha.split():
    print(i[0].capitalize(),end='')



alpha=input("문자열 입력:")

rem=alpha.split('@')

print(rem)
print(f"ID: {rem[0]}")
print(f"도메인: {rem[1]}")



x,y,z=input("점수를 입력하세요: ").split()

print(x,y,z)


s=int(x)+int(y)+int(z)
print(s)


str= 'apple......'
str1=str.strip('.')
print(str1)









