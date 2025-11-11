import docx                                 #импорт библиотек
import matplotlib.pyplot as plt
import pandas as pd

doc = docx.Document('lion.docx')                 #открытие файла
text = ' '                                     #сам текст
for paragraph in doc.paragraphs:                #чтение текста
    text += paragraph.text

punc = '/?!.,"«»[](){}-–:;—_1234567890xiv'      #удаление ненужных символов
for i in range(0, len(punc)) :
    if punc[i] in text : 
        text = text.replace(punc[i], ' ')
text = text.lower()                             #преобразование в нижний регистр
text = text.split()                             #разделение текста
words = {}                                  #словарь для слов
for item in text:                           #нахождение слов в тексте
    if item in words:
        words[item] += 1
    else:
        words[item] = 1
slovo = []                      #список для Слов
kolich = []                       #список для Частоты встречи слова(раз)
procent = []                       #список для Частоты встречи слова(проценты)
for key in words.keys():               #счетчик слов и их частоты
    kolich.append(words[key])
    slovo.append(key)
    procent.append(int(words[key])/len(words)*100)
slovli = {'Слово': slovo, 'Частота встречи, раз' : kolich, 'Частота встречи в %' : procent}
dF = pd.DataFrame(slovli)   #преобразование в таблицу
print(dF)                   #вывод таблицы
doc = docx.Document('lion.docx')            #чтение файла
textik = ''                                 #текст
for paragraph in doc.paragraphs:             #чтение текста
    textik += paragraph.text
punc = '/?!.,"«»[](){}-–:;—_1234567890xiv'     #удаление ненужных символов
for i in range(0, len(punc)) :
    if punc[i] in textik : 
        textik = textik.replace(punc[i], ' ')
textik = textik.lower()                          #преобразование в нижний регистр
c_list = []                             #список для с
for c in textik:                        #поиск с
    c_list.append(c)                    
ch = {}                         #Словарь новый
for item in c_list:             #Поиск букв
    if item in ch:
        ch[item] += 1
    else:
        ch[item] = 1
value = []                              #списки
nuv = []
for key in ch.keys():                      #перебирать словарь
    nuv.append(ch[key])
    value.append(key)
plt.bar(value, nuv)                     #создаем график через бар
plt.xlabel("буквы")                 #называем оси и сам график
plt.ylabel("Количество")
plt.title("Гистограмма количества букв")
plt.show()                  #показ графика