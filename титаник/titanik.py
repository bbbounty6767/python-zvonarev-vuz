import pandas as pd
import numpy as np

# 1. Загружаем полноценный тренировочный датасет с реальной исторической статистикой
df = pd.read_csv('титаник/train.csv')

# Первичный осмотр
n = int(input("Введите количество строк для вывода в начале таблицы: "))
print(f"\n--- Первые {n} строк таблицы ---")
print(df.head(n))

print(f"\nРазмер исходной таблицы: {df.shape}")


# --- Часть III. Обработка пропущенных значений ---
# Заполняем пропуски в возрасте (Age) медианным значением
median_age = df['Age'].median()
df['Age'] = df['Age'].fillna(median_age)

# Удаляем строки с отсутствующим портом посадки (Embarked)
if 'Embarked' in df.columns:
    df = df.dropna(subset=['Embarked'])

# Проверка доли пропусков в Cabin (если > 50%, удаляем столбец)
if 'Cabin' in df.columns:
    cabin_null_percent = df['Cabin'].isnull().sum() / len(df)
    if cabin_null_percent > 0.5:
        df = df.drop(columns=['Cabin'])
        print(f"\nСтолбец Cabin удален (>50% пропусков)")

print(f"Размер таблицы после очистки: {df.shape}")


# --- Часть IV. Анализ данных с помощью NumPy ---
survived_arr = df['Survived'].to_numpy()
sex_arr = df['Sex'].to_numpy()
age_arr = df['Age'].to_numpy()
fare_arr = df['Fare'].to_numpy()

total_survived_pct = (survived_arr.sum() / len(survived_arr)) * 100
print(f"\n--- Общий процент выживших: {total_survived_pct:.2f}% ---")

men_mask = (sex_arr == 'male')
women_mask = (sex_arr == 'female')

print(f"Процент выживших мужчин: {(survived_arr[men_mask].sum() / men_mask.sum()) * 100:.2f}%")
print(f"Процент выживших женщин: {(survived_arr[women_mask].sum() / women_mask.sum()) * 100:.2f}%")

print(f"Средний возраст мужчин: {age_arr[men_mask].mean():.2f} лет")
print(f"Средний возраст женщин: {age_arr[women_mask].mean():.2f} лет")


# --- Часть V. Фильтрация данных ---
task1 = df[(df['Sex'] == 'male') & (df['Age'] > 30) & (df['Pclass'] == 1)]
print(f"\n--- Задание 1: Мужчины > 30 лет в 1 классе (всего: {len(task1)}) ---")

task2 = df[((df['Age'] < 18) | (df['Sex'] == 'female')) & (df['Survived'] == 1)]
print(f"--- Задание 2: Пассажиры < 18 лет ИЛИ выжившие женщины (количество: {len(task2)}) ---")


# --- Часть VI. Группировка и агрегирование (исправленная статистика) ---
print("\n--- Группировка по классу и полу ---")
grouped_class_sex = df.groupby(['Pclass', 'Sex']).agg(
    passenger_count=('Pclass', 'count'),
    mean_age=('Age', 'mean'),
    survival_rate=('Survived', lambda x: (x.sum() / len(x)) * 100),
    mean_fare=('Fare', 'mean')
).reset_index()
print(grouped_class_sex)

print("\n--- Группировка по порту посадки ---")
grouped_embarked = df.groupby('Embarked').agg(
    passenger_count=('Embarked', 'count'),
    survival_rate=('Survived', lambda x: (x.sum() / len(x)) * 100)
).reset_index()
print(grouped_embarked)


# --- Часть VII. Сохранение результатов внутрь папки 'титаник' ---
df.to_csv('титаник/titanic_processed.csv', index=False)
grouped_class_sex.to_csv('титаник/titanic_statistics.csv', index=False)
print("\n[INFO] Файлы успешно сохранены в папку 'титаник'!")
