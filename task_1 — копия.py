time_str = '1h 45m,360s,25m,30m 120s,2h 60s'
total_minutes = 0

for t in time_str.split(','):
    minutes = 0
    t = t.replace(' ', '')
    if 'h' in t:
        h_index = t.index('h')
        minutes += int(t[:h_index]) * 60
        t = t[h_index+1:]
    if 'm' in t:
        m_index = t.index('m')
        minutes += int(t[:m_index])
        t = t[m_index+1:]
    if 's' in t:
        s_index = t.index('s')
        minutes += int(t[:s_index]) // 60
    total_minutes += minutes

print(total_minutes)
