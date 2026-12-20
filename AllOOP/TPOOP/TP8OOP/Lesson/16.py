""" Example:DataFrameClass """

class DataFrame:
    def __init__(self, data):
        self.data = data

    def __str__(self):
        result = ""
        for i, value in enumerate(self.data):
            result += f"i{i}\t{value}\n"
        return result

    def __len__(self):
        return len(self.data)

    def __add__(self, other):
        if not isinstance(other, (int, float)):
            return NotImplemented

        return DataFrame([x + other for x in self.data])

    def __mul__(self, other):
        if not isinstance(other, (int, float)):
            return NotImplemented

        return DataFrame([x * other for x in self.data])

    def sum(self):
        return sum(self.data)

    def mean(self):
        if len(self.data) == 0:
            return 0

        return self.sum() / len(self.data)

df = DataFrame([1, 2, 3, 4, 5])

print("Original Data:")
print(df)

print("Length:", len(df))
print("Sum:", df.sum())
print("Mean:", df.mean())

df_add = df + 3
df_mul = df * 2

print("After Addition:")
print(df_add)

print("After Mutiplication:")
print(df_mul)