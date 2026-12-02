# Sierpinski Triangle ASCII Art Generator
import sys

def sierpinski(n):
    """Generate Sierpinski triangle of order n."""
    if n == 0:
        return ['*']
    smaller = sierpinski(n - 1)
    width = len(smaller[-1]) * 2 + 1
    top = [s.center(width) for s in smaller]
    bottom = [s + ' ' + s for s in smaller]
    return top + bottom

def render(n=4):
    triangle = sierpinski(n)
    for row in triangle:
        print(row.rstrip())

if __name__ == '__main__':
    order = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    render(order)
