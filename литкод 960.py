strs = ["abc"]

n = len(strs) # строки
m = len(strs[0]) # столбцы

# особый случай - один столбец
if m == 1:
    answer = 0
else:
    # dp[i] - максимальное количество столбцов, которые можно оставить, если последний столбец имеет индекс i
    dp = []
    
    # заполняем массив dp единицами
    for i in range(m):
        dp.append(1)
    
    # перебираем все пары столбцов (i, j) где i < j
    for j in range(1, m):
        for i in range(j):
            # проверяем, можно ли добавить столбец j после столбца i
            can_add = True
            
            # проверяем для всех строк условие strs[row][i] <= strs[row][j]
            for row in range(n):
                char_i = strs[row][i]
                char_j = strs[row][j]
                
                if char_i > char_j:
                    can_add = False
                    break
            
            # если можно добавить стодбец j после столбца i
            if can_add:
                # обновляем значение dp[j]
                new_value = dp[i] + 1
                if new_value > dp[j]:
                    dp[j] = new_value
    
    # ищем максимальное количество столбцов, которые можно оставить
    max_keep = dp[0]
    for i in range(1, m):
        if dp[i] > max_keep:
            max_keep = dp[i]
    
    answer = m - max_keep

print(answer)