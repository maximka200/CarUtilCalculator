from bs4 import BeautifulSoup

html = """<tbody class="TableBlock__body-tFxf5"><tr><td><div class="MarkupText TableRow__row-tDb1f"><p>Электро и последовательные гибриды</p></div></td><td>..."""  # Вставь сюда весь HTML

soup = BeautifulSoup(html, "html.parser")
rows = soup.find_all("tr")

data = []

for row in rows:
    cells = row.find_all("td")
    if not cells:  # Пропускаем пустые строки
        continue

    row_data = {}

    # Объем двигателя — первая колонка
    engine_volume = cells[0].get_text(strip=True)
    row_data['engine_volume'] = engine_volume if engine_volume else None

    # Остальные колонки
    col_names = ['power_range', 'value1', 'value2', 'value3', 'value4']  # Можно подставить реальные имена
    for i, cell in enumerate(cells[1:], start=0):
        text = cell.get_text(strip=True)

        # Если есть "/", разделяем и приводим к float/int
        if "/" in text:
            parts = [p.replace(" ", "").replace(",", ".") for p in text.split("/")]
            # Попытка превратить в числа
            numbers = []
            for p in parts:
                try:
                    if '.' in p:
                        numbers.append(float(p))
                    else:
                        numbers.append(int(p))
                except:
                    numbers.append(p)
            row_data[col_names[i]] = numbers
        else:
            # Пытаемся превратить в число
            t = text.replace(" ", "").replace(",", ".")
            try:
                row_data[col_names[i]] = float(t) if "." in t else int(t)
            except:
                row_data[col_names[i]] = text

    data.append(row_data)

# Пример вывода
for d in data:
    print(d)
