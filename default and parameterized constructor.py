class Demo:
    def __init__(self, name="Guest"):
        self.name = name

    def show(self):
        print(self.name)

a = Demo()
b = Demo("Anju")

a.show()
b.show()
