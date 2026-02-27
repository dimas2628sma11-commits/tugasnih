import turtle
import math

# Setup layar
screen = turtle.Screen()
screen.bgcolor("white")

t = turtle.Turtle()
t.speed(0)
t.color("green")
t.left(90)          # Menghadap ke atas
t.penup()
t.goto(0, -250)
t.pendown()

# Fungsi Fibonacci
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

# Fungsi menggambar Fibonacci Tree
def draw_fib_tree(n, length):
    if n == 0:
        return
    
    # Gambar batang
    t.forward(length)
    
    if n > 1:
        # Cabang kanan
        t.right(30)
        draw_fib_tree(n - 1, length * 0.7)
        
        # Kembali ke posisi awal cabang
        t.left(30)
        
        # Cabang kiri
        t.left(30)
        draw_fib_tree(n - 2, length * 0.7)
        
        # Kembali lurus
        t.right(30)
    
    # Kembali ke pangkal
    t.backward(length)

# Panggil fungsi
draw_fib_tree(8, 120)

t.hideturtle()
screen.mainloop()