class BMW:
    def max_speed(self):
        print("The Max Speed Of BMW Is 190 Mph")
    def color(self):
        print("The Color Of BMW Is Usually Black")
    def model(self):
        print("The BMW Model is M5 CS")
        print("\n")
class Ferrari:
    def max_speed(self):
        print("The Max Speed Of Ferrari Is 211 Mph")
    def color(self):
        print("The Color Of BMW Is Usually Red")
    def model(self):
        print("The BMW Model is LaFerrari")
obj_BMW = BMW()
obj_Ferrari = Ferrari()
for car in (obj_BMW,obj_Ferrari):
    car.max_speed()
    car.color()
    car.model()