'''
def stringBuilder(string):
    number_list=[]
    string_list=[]
    current_number =0 
    current_string = ""
    length = len(string)
    counter = 1
    while counter <= length:
        for char in string:
            if char.isdigit():
                current_number = current_number*10+int(char)
            elif char =='[':
                number_list.append(current_number)
                string_list.append(current_string)
                current_number = 0 
                current_string = ""
            elif char == ']':
                k = number_list.pop()
                prev_string = string_list.pop()
                current_string = prev_string+current_string *k
            else:
                current_string += char 
        counter+=1
        return current_string
string = input()
result = stringBuilder(string)
print(result)'''
'''
list_a = [1,2,[3,4,5,[6,7]]]

print(list_a[2][3][0])
        '''
        
'''array = ["RED","BLUE","GREEN"]
#print(array)
max_word = max([len(word) for word in array])
print(max_word)   
    

for i in range((max_word)):
    
    for j in array:
        if i < len(j):
            print(j[i],end=" ")
        else:
            print(" ",end=" ")
    print()'''
    
    
string = "abcdeabcdc"
dict_a = {}
duplicate_string = ""
for i in string:
    if i not  in duplicate_string:
        count = (string.count(i))
        dict_a[i] = count
    duplicate_string += i 

    
print(dict_a)

        

    