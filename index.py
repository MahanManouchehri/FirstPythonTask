from functools import reduce

file = open("text1.txt", "r")
content = file.read()
file.close()

file = open("text2.txt", "r")
signs = file.read()
file.close()

ListedContent = list(content)
ListedSigns = list(signs)

def concat(list):
    return reduce(lambda a, b: a + b, list)





############################################ task1
hc = []
for i in ListedContent:
    if i not in ListedSigns:
        hc.append(i)

cleared = []
for index,i in enumerate(hc):
    if i in ['0','1','2','3','4','5','6','7','8','9']:
        before = hc[index-1] if index > 0 else " "
        after = hc[index+1] if index < len(hc)-1 else " "
        
        if before == ' ' and after == ' ':
            cleared.append(i)
    else:
        cleared.append(i)
final1 = concat(cleared)

print(f"task1: {final1}")


############################################ task2
seperated = final1.split(' ')
wordcounts = len(seperated)
print(f"task2: {wordcounts}")




############################################ task3
longest = ''
for i in seperated:
    if len(i) > len(longest):
        longest = i
        
print(f"task3: {longest}")






# text2 remove from text1      done
# numbers near words remove    done
# count of words               done
# which word is longest