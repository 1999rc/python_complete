class LineItem:
    def __init__(self,description,weight,price):
        self.description=description
        self.weight=weight 
        self.price=price 
    def subtotal(self):
        return self.weight*self.price 
rasins=LineItem('golden rasin',10,6.35)
rasins.subtotal()
#and the output is:-139.0
