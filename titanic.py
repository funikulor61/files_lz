import pandas as pd                             #Импортируем библиотеки
import matplotlib.pyplot as plt
l = pd.read_parquet("titanic.parquet")          #Читаем файл .parquet
l.to_csv("titanic.csv")                         #файл запишем в .csv
dF = pd.read_csv('titanic.csv')                     #Читаем файл .csv
class_Surv = dF.groupby(['Pclass', 'Survived']).size().unstack(fill_value=0)            #  Группировка
surv = class_Surv.div(class_Surv.sum(axis=1), axis=0) * 100     #Рассчитывать проценты
gisto = surv.plot(kind='bar', stacked=True)             #Построение гистаграмму
plt.title('Выживаемость пассажиров Титаника')       #Настройки гистограммы
plt.xlabel('Класс билета ')                     #Подписываем по осям
plt.ylabel('Выживаемость (%)')
plt.legend(['Не выжил', 'Выжил'])
plt.xticks(rotation=0)                  #Не поворачиваем метки оси X
plt.tight_layout()                      #аккуратное размещение графиков 
plt.show()                  #Выводим график