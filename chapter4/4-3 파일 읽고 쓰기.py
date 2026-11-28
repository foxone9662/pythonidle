f=open("새파일.txt",'w')
f.close()


#파일 객체=open(파일_이름, 파일_열기_모드)

# r:읽기모드/w:쓰기모드/a:추가모드

f=open("C:/doit/새파일.txt", 'w')
for a in range(1,11):
    data = "%d번째 줄입니다.\n" %a
    f.write(data)

f.close()


#readline 함수

f=open("C:/doit/새파일.txt",'r')
while True:
    line= f.readline()
    if not line:
        break
    print(line,end='')
f.close()


while True:
    data=input()
    if not data:
        break
    print(data)


#readlines 함수

f=open("C:/doit/새파일.txt",'r')
lines= f.readlines()
for 유민 in lines:
    print(유민)
f.close()

#파일 객체를 for문과 함께 사용하기=readlines와 비슷

f=open('C:/doit/새파일.txt','r')
for line in f:
    print (line)

f.close()


#파일에 새로운 내용 추가하기

f=open('C:/doit/새파일.txt','a')
for i in range(11,20):
    data= "%d번째 줄입니다." % i
    f.write(data)
f.close() 

#with문

with open("foo.txt",'w',encoding='UTF-8') as f:
    f.write("박유민 빵빵구")