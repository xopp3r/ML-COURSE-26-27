from typing import List


def hello(name: str = None) -> str:
    return f'Hello, {name}!' if name else 'Hello!'


ROMAN_DIGITS = [
    (1000, 'M'), (900, 'CM'), (500, 'D'), (400, 'CD'),
    (100, 'C'), (90, 'XC'), (50, 'L'), (40, 'XL'),
    (10, 'X'), (9, 'IX'), (5, 'V'), (4, 'IV'),
    (1, 'I'),
]


def int_to_roman(num: int) -> str:
    result = []
    for value, digit in ROMAN_DIGITS:
        count, num = divmod(num, value)
        result.append(digit * count)
    return ''.join(result)


def longest_common_prefix(strs_input: List[str]) -> str:
    stripped = [s.lstrip() for s in strs_input]
    prefix = []
    for chars in zip(*stripped):
        if len(set(chars)) != 1:
            break
        prefix.append(chars[0])
    return ''.join(prefix)


def primes() -> int:
    found = []
    candidate = 2
    while True:
        if all(candidate % p for p in found if p * p <= candidate):
            found.append(candidate)
            yield candidate
        candidate += 1


class BankCard:
    def __init__(self, total_sum: int, balance_limit: int = None):
        self.total_sum = total_sum
        self.balance_limit = balance_limit

    def __call__(self, sum_spent: int) -> None:
        if sum_spent > self.total_sum:
            message = f'Not enough money to spend {sum_spent} dollars.'
            print(message)
            raise ValueError(message)
        self.total_sum -= sum_spent
        print(f'You spent {sum_spent} dollars.')

    def __str__(self) -> str:
        return 'To learn the balance call balance.'

    @property
    def balance(self) -> int:
        if self.balance_limit is not None:
            if self.balance_limit <= 0:
                message = 'Balance check limits exceeded.'
                print(message)
                raise ValueError(message)
            self.balance_limit -= 1
        return self.total_sum

    def put(self, sum_put: int) -> None:
        self.total_sum += sum_put
        print(f'You put {sum_put} dollars.')

    def __add__(self, other: 'BankCard') -> 'BankCard':
        # None means "no limit", so it wins over any number
        if self.balance_limit is None or other.balance_limit is None:
            limit = None
        else:
            limit = max(self.balance_limit, other.balance_limit)
        return BankCard(self.total_sum + other.total_sum, limit)
