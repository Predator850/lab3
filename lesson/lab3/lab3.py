import time

# ============================================================
# АВТОМАТ МУРА
# ============================================================
class MooreMachine:
    def __init__(self):
        self.start_state = "PATROL"
        self.state = self.start_state

        self.transitions = {
            "PATROL": {"SEE": "CHASE", "LOSE": "PATROL", "CLOSE": "CHASE"},
            "CHASE":  {"SEE": "CHASE", "LOSE": "PATROL", "CLOSE": "ATTACK"},
            "ATTACK": {"SEE": "ATTACK", "LOSE": "PATROL", "CLOSE": "ATTACK"},
        }
        self.outputs = {
            "PATROL": "patrol",
            "CHASE":  "chase",
            "ATTACK": "attack",
        }

    def reset(self):
        self.state = self.start_state

    def step(self, inp):
        self.state = self.transitions[self.state][inp]
        return self.state

    def get_output(self):
        return self.outputs[self.state]


# ============================================================
# АВТОМАТ МИЛИ
# ============================================================
class MealyMachine:
    def __init__(self):
        self.start_state = "PATROL"
        self.state = self.start_state

        self.transitions = {
            "PATROL": {"SEE": ("CHASE", "chase"),
                       "LOSE": ("PATROL", "patrol"),
                       "CLOSE": ("CHASE", "chase")},
            "CHASE":  {"SEE": ("CHASE", "chase"),
                       "LOSE": ("PATROL", "patrol"),
                       "CLOSE": ("ATTACK", "attack")},
            "ATTACK": {"SEE": ("ATTACK", "attack"),
                       "LOSE": ("PATROL", "patrol"),
                       "CLOSE": ("ATTACK", "attack")},
        }

    def reset(self):
        self.state = self.start_state

    def process(self, inp):
        next_state, output = self.transitions[self.state][inp]
        self.state = next_state
        return output


# ============================================================
# МАШИНА ТЬЮРИНГА (вариант 6)
# ============================================================
class TuringMachine:
    def __init__(self, input_string):
        self.tape = list(input_string) + ["_"]
        self.head = 0
        self.state = "qP"
        self.halted = False

        self.transitions = {
            ("qP", "S"): ("qK", "K", "R"),
            ("qP", "L"): ("qP", "P", "R"),
            ("qP", "D"): ("qK", "K", "R"),
            ("qK", "S"): ("qK", "K", "R"),
            ("qK", "L"): ("qP", "P", "R"),
            ("qK", "D"): ("qA", "A", "R"),
            ("qA", "S"): ("qA", "A", "R"),
            ("qA", "L"): ("qP", "P", "R"),
            ("qA", "D"): ("qA", "A", "R"),
        }

    def step(self):
        if self.halted:
            return
        if self.head >= len(self.tape):
            self.tape.append("_")
        symbol = self.tape[self.head]
        if symbol == "_":
            self.halted = True
            return
        key = (self.state, symbol)
        if key not in self.transitions:
            self.halted = True
            return
        new_state, write_symbol, direction = self.transitions[key]
        self.state = new_state
        self.tape[self.head] = write_symbol
        if direction == "R":
            self.head += 1
        elif direction == "L":
            self.head -= 1

    def run(self, max_steps=10000):
        steps = 0
        while not self.halted and steps < max_steps:
            self.step()
            steps += 1
        result = "".join(self.tape).replace("_", "")
        return result, steps


# ============================================================
# ТАЙМЕР
# ============================================================
def benchmark(n=10000):
    base = ["SEE", "CLOSE", "LOSE", "SEE", "CLOSE", "CLOSE", "LOSE"]
    sequence = (base * ((n + len(base) - 1) // len(base)))[:n]

    moore = MooreMachine()
    start = time.perf_counter()
    for e in sequence:
        moore.step(e)
        _ = moore.get_output()
    moore_time = time.perf_counter() - start

    mealy = MealyMachine()
    start = time.perf_counter()
    for e in sequence:
        _ = mealy.process(e)
    mealy_time = time.perf_counter() - start

    print(f"Событий: {n}")
    print(f"Moore время: {moore_time:.8f} с")
    print(f"Mealy время: {mealy_time:.8f} с")
    print(f"Разница: {abs(moore_time - mealy_time):.8f} с")
    if mealy_time < moore_time:
        print("Быстрее: Mealy")
    elif moore_time < mealy_time:
        print("Быстрее: Moore")
    else:
        print("Одинаково")


# ============================================================
# ЗАПУСК ВСЕГО
# ============================================================
if __name__ == "__main__":
    print("    Автомат Мура    ")
    m = MooreMachine()
    for e in ["SEE", "CLOSE", "CLOSE", "LOSE"]:
        m.step(e)
        print(e, "->", m.state, "| выход:", m.get_output())

    print("\n    Автомат Мили    ")
    m2 = MealyMachine()
    for e in ["SEE", "CLOSE", "CLOSE", "LOSE"]:
        out = m2.process(e)
        print(e, "->", m2.state, "| выход:", out)

    print("\n    Машина Тьюринга    ")
    tm = TuringMachine("SDLSD")
    res, steps = tm.run()
    print("Вход: SDLSD")
    print("Результат:", res)
    print("Шагов:", steps)

    print("\n    Сравнение по времени    ")
    benchmark(10000)