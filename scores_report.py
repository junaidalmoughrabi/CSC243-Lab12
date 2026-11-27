records = {}

try:
    with open('scores.txt', 'r') as file:
        for line in file:
            name, score = line.strip().split(',')
            try:
                records[name] = int(score)
            except ValueError:
                continue
except FileNotFoundError:
    print('File not found.')

else:
    if 'Karim' in records:
        print(records['Karim'])
    print(len(records))

    if 'Maya' in records:
        records['Maya'] = 88
    if 'Nour' in records:
        del records['Nour']

    with open('scores.txt', 'w') as file:
        for name in records:
            file.write(f'{name},{records[name]}\n')

    with open('pass.txt', 'w') as file:
        for name in records:
            if records[name] >= 60:
                file.write(name + '\n')
