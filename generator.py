import re
from typing import Callable, Iterator

def generator_numbers(text: str) -> Iterator[float]:
    pattern = re.compile(r'(?<=\s)\d+(?:\.\d+)?(?=\s)')
    for m in pattern.finditer(f' {text} '):
        yield float(m.group())

def sum_profit(text: str, func: Callable[[str], Iterator[float]]) -> float:
    return round(sum(func(text)), 2)
