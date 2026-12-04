class Stack:
    def __init__(self):
        self.items = []

    def push(self, item: int) -> None:
        """Добавление элемента"""
        self.items.append(item)

    def pop(self) -> int:
        """Поиск и удаление"""
        if not self.items:
            raise IndexError("Стэк пустой")

        return self.items.pop()

    def peek(self) -> int:
        """Поиск"""
        if not self.items:
            raise IndexError("Стэк пустой")

        return self.items[-1]

    def __len__(self) -> int:
        return len(self.items)

    def __bool__(self) ->bool:
        return bool(self.items)