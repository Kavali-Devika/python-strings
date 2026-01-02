'''array = input()
words = array.split()

maximum_length = 0    

for i in words:
    if len(i) > maximum_length:
        maximum_length = len(i)
        
for j in range(maximum_length):
    rows_each_letter = ""
    for k in words:
        if len(k)>j:
            rows_each_letter += k[j]+" "
        else:
            rows_each_letter += "  "
    print(rows_each_letter)


'''
'''def stringBuilder(string):
    number_list = []
    string_list = []
    current_number = 0 
    current_string = ""
    
    for i in string:
        if i.isdigit():
            current_number = current_number * 10 + int(i)
        elif i == '[]':
            number_list.append(current_number)
            string_list.append(current_string)
            current_number = 0 
            current_string =""
        elif i == ']':
            k = number_list.pop()
            previous_string = string_list.pop()
            current_string = previous_string+current_string*k
        else:
            current_string += i 
    return current_string

string = input()
result = stringBuilder(string)
print(result)'''



'''n = int(input())
m = int(input())

a = list(map(int,input().split()))
b = list(map(int,input().split()))

for num in a:
    if num not in b:
        print(num,end=" ")'''
        
        
'''def is_happy(n):
    
    seen_numbers = set()
    
    while n != 1 :
        if n in seen_numbers:
            return False 
        
        seen_numbers.add(n)
        
        sum_a = 0 
        for i in str(n):
            sum_a += int(i)**2 
        n = sum_a 
    return True
n = int(input())
print(is_happy(n))'''





'''words = input()
split_words = words.split()
first_word = list(split_words[0]) 

for i in split_words[1:]:
    list_a =[]
    for j in first_word:
        if j in i:
            list_a.append(j)
            i = i.replace(j,"",1)
    first_word = list_a 
print(first_word)'''
        
    
    
    
'''string = input()
split_words = string.split()

arrange_sen = [""]*len(split_words)

for i in split_words:
    for j in i:
        if j.isdigit():
            position = int(j)-1 
            without_digit_word = i.replace(j,"")
            arrange_sen[position] = without_digit_word 
print(" ".join(arrange_sen))'''
    
    
    
'''def countSalutes(string):
    right_count = 0 
    salutes = 0 
    
    for i in string:
        if i == ">":
            right_count+= 1 
        elif i == "<":
            salutes += right_count 
    return salutes*2 
string = input()
print(countSalutes(string))''' 


a = list(map(int,input().split()))
n = int(input())
list_a = []

for i in range(len(a)):
    for j in range(i+1,len(a)):
        if a[i]+a[j] == n :
            list_a.append((a[i],a[j]))
print(list_a)  


