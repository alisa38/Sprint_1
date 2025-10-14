types = {
    1: 'Блокирующий',
    2: 'Критический',
    3: 'Значительный',
    4: 'Незначительный',
    5: 'Тривиальный'
} 

tickets = {
    1: ['API_45', 'API_76', 'E2E_4'],
    2: ['UI_19', 'API_65', 'API_76', 'E2E_45'],
    3: ['E2E_45', 'API_45', 'E2E_2'],
    4: ['E2E_9', 'API_76'],
    5: ['E2E_2', 'API_61']
} 

# Функция для удаления дубликатов и распределения тикетов
def unique_tickets(tickets):
    seen = set()
    result = {}
    for k in sorted(tickets):
        uniq = []
        for t in tickets[k]:
            if t not in seen:
                uniq.append(t)
                seen.add(t)
        result[k] = uniq
    return result

def tickets_by_type(types, tickets):
    unique = unique_tickets(tickets)
    return {types[k]: v for k, v in unique.items()}

tickets_by_type = tickets_by_type(types, tickets)
print(tickets_by_type)
