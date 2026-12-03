import turtle

t=turtle.Turtle()
t.screen.bgcolor('black')
t.pensize(2)
t.color('green')
t.left(90)
t.penup()
t.backward(200)  
t.pendown()
t.speed(0)

def tree(i, is_trunk=True):
    if i < 10:
        return
    else:
        t.color('green' if is_trunk else 'maroon')
        t.forward(i)
        t.color('pink')
        t.circle(3)
        t.color('maroon')
        t.left(20)
        tree(3*i/4)
        t.right(40)
        tree(3*i/4)
        t.left(20)
        t.backward(i)

tree(100)
turtle.update()
turtle.done()
    