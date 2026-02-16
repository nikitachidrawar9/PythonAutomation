class husband():

    def m2(self):
        name="Pranav"
        print(name)

class Wife(husband):
    def m2(self):
        name="Nikita"
        super().m2()
        print(name)

w=Wife()
w.m2()