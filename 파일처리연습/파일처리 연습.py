#파일처리 예제


        

'''
f= open("hello.txt","w")

f.write("hello!\n")
f.write("bye!\n")
f.write("once overwrite")

f.close()

print("파일 쓰기 완료!")


f=open("hello.txt","a")

f.write("\n12345678\n")
f.write("wukong")

f.close()

print("파일 추가 완료!")


f=open("hello.txt","r")

result=f.read()
print(result)

f.close()



f= open("student.txt","r",encoding='UTF-8')

res=f.readlines()


for i in res:
    i=i.strip()
    st=i.split(",")
    for i in st:
        print(i)

f.close()



f=open("GUGUDAN.txt","w")
a=int(input("단 입력:"))


for i in range (9):
    print(f"{a}*{i+1}={a*(i+1)}")
    f.write(f"{a}*{i+1}={a*(i+1)}\n")

f.close()
print("파일쓰기완료!")
'''

f=open("num.txt","r",encoding='UTF-8')
x=open("result.txt","w")
add=0
cnt=0


for i in f.readlines():
    i=int(i)
    add+=i
    cnt+=1

x.write(f"합= {add}\n")
x.write(f"평균={add/cnt}")

f.close()
x.close()

print("파일쓰기완료!")




    




        





    
        
        
        
        

