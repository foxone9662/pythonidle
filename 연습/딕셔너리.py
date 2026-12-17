#딕셔너리
phone={}
phone['kim']='123-4576'
phone['lee']='456-7890'
phone['jung']='789-1234'
print(phone)



#추가하기
result=phone.get('kim')  #함수는 (소괄호) dict 대입은 [대괄호]
print(result)
result=phone.get('choi')  #none출
print(result)

#result=phone['choi']
#print(result)
#오류


#삭제하기

result=phone.pop('kim')
print(result)  #키에 해당하는 value값 출력
print(phone)
del phone['lee']
print(phone)
phone.clear()
print(phone)

phone={'kim': '123-4576', 'lee': '456-7890', 'jung': '789-1234'}

for x in phone:
    print(x)

print(phone.keys())
print(phone.values())
print(phone.items()) #튜플들 모임

for i in phone.items():
    print(i)


#정렬하기

print(sorted(phone))
print(sorted(phone.values()))
name=list(phone) #key를 리스트로 변환
print(name)




    


    

                 

