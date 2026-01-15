# CarUtilCalculator

Сервис для расчёта полной стоимости ввезённого автомобиля с учётом утильсбора, таможенной пошлины и таможенного сбора.  
Позволяет пользователям быстро узнать стоимость авто в рублях по заданным характеристикам и типу импортёра, а также сохраняет историю последних расчётов для удобного доступа.

**Ссылка на рабочий проект:** https://maxosiches.pythonanywhere.com/

## Технологии
* **Python 3.13**
* **Django 6.0.1**
* **Bootstrap 5**

## Скриншоты
<img width="1419" height="713" alt="изображение" src="https://github.com/user-attachments/assets/de57fea7-cd27-45a2-811a-929980a0d830" />


## Как запустить проект локально
1. **Клонируйте репозиторий:**
   ```bash
   git clone https://github.com/maximka200/CarUtilCalculator
   ```
2. **Создайте и активируйте виртуальное окружение:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # для Linux/Mac
   venv\Scripts\activate     # для Windows
   ```
3. **Установите зависимости:**
   ```bash
   pip install -r requirements.txt
   ```
4. **Выполните миграции:**
   ```bash
   python manage.py migrate
   ```
5. **Создайте админа**
   ```bash
    python manage.py createsuperuser
   ```
6. **Запустите сервер:**
   ```bash
   python manage.py runserver
   ```
 7. **Загрузка стартовых данных в бд (правила для пошлин):**
 ```bash
   python manage.py load_customs_fee
   python manage.py load_util_fee_rules
   python manage.py load_customs_fee_rules
 ```
8. **Откройте проект в браузере:**
   Перейдите по ссылке: http://127.0.0.1:8000/
