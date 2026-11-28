# 딕셔너리 자료형 기본

dic={'name': 'huigyeom','phone':'010-9068-6749','birth':'060218'}

# 딕셔너리 쌍 추가,삭제

a={1:'a'}
a[2]= 'b'
print(a)
a['name']='pey'
print(a)

del a[1]
print(a)


#딕셔너리의 활용

grade={'pey':10,'julliet':90}

# print(grade['pey']) >>> 10

#딕셔너리 주의 사항
# 중복 key값 설치X/ key 값에 mutable 변수 X


#딕셔너리 관련 함수

alpha={'name':'huigyeom','phone':'010-9068-6749','birth':'0218'}

print(alpha.keys())  #key만 모아서 정렬
print(alpha.values()) #value만 모아서 정렬
print(alpha.items()) # key value 쌍얻기
print(a.get('height','값이 존재하지 않음')) #get함수는 출력을 다른걸 할수있으
print('name' in alpha) #true false로 조사
print(a.clear())
