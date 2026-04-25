def turing_machine(tape_string, rules, start_state='q0'):
    # Создаем ленту: пустое место + число + пустое место
    # Используем '_' как символ лямбда
    tape = list('_' + tape_string + '_')
    pos = 0  # Начинаем с самой левой пустой ячейки (как в условии)
    state = start_state

    print(f"Старт. Лента (первые 10 симв.): {''.join(tape[:10])}...")

    steps = 0
    while steps < 2000:  # Ограничитель, чтобы не зависло
        symbol = tape[pos]

        if (state, symbol) not in rules:
            print(f"ОШИБКА на шаге {steps}: Состояние {state}, символ '{symbol}' не найден в правилах!")
            break

        new_sym, move, next_state = rules[(state, symbol)]
        tape[pos] = new_sym
        state = next_state

        if move == 'R':
            pos += 1
        elif move == 'L':
            pos -= 1
        elif move == 'S':
            print(f"Успешная остановка (S) на шаге {steps}")
            break
        steps += 1

    result = "".join(tape).strip('_')
    return result

rules_task2 = {
    ('q0', '_'): ('_', 'R', 'q1'), 
    ('q1', '2'): ('0', 'R', 'q1'),
    ('q1', '1'): ('2', 'R', 'q1'),
    ('q1', '0'): ('1', 'R', 'q1'),
    ('q1', '_'): ('_', 'S', 'q1')  
}

test_input = '2' * 814 + '1' * 185 + '0' * 1
output = turing_machine(test_input, rules_task2)

# Считаем сумму
final_sum = sum(int(char) for char in output if char.isdigit())
print(f"Итоговая сумма цифр: {final_sum}")
