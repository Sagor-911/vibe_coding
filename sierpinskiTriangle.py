from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import random

# Global state
points = []        # store generated points
pointx, pointy = 20, 100
endPoints = [(-150, -150), (150, -150), (0, 150)]
total_points = 50000  # how many to generate
batch_size = 10      # how many new points per frame


def draw_points():
    glPointSize(1)
    glColor3f(1.0, 1.0, 1.0)
    glBegin(GL_POINTS)
    for (x, y) in points:
        glVertex2f(x, y)
    glEnd()


def draw_Tri():
    glLineWidth(2)
    glBegin(GL_LINES)
    glColor3f(1.0, 1.0, 1.0)
    glVertex2f(-150, -150); glVertex2f(150, -150)
    glVertex2f(150, -150); glVertex2f(0, 150)
    glVertex2f(0, 150); glVertex2f(-150, -150)
    glEnd()


def generate_points():
    global pointx, pointy
    for _ in range(batch_size):
        if len(points) >= total_points:
            return
        vx, vy = random.choice(endPoints)
        xm = (vx + pointx) / 2
        ym = (vy + pointy) / 2
        points.append((xm, ym))
        pointx, pointy = xm, ym


def iterate():
    glViewport(0, 0, 500, 500)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    glOrtho(-250, 250, -250, 250, 0.0, 1.0)
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()


def showScreen():
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()
    iterate()
    draw_Tri()
    draw_points()
    glutSwapBuffers()


def update(value):
    generate_points()
    glutPostRedisplay()               # trigger redraw
    glutTimerFunc(10, update, 0)      # call again after 10ms


# Setup
glutInit()
glutInitDisplayMode(GLUT_RGBA | GLUT_DOUBLE)
glutInitWindowSize(500, 500)
glutInitWindowPosition(710, 290)
wind = glutCreateWindow(b"Animated Sierpinski Triangle")
glutDisplayFunc(showScreen)
glutTimerFunc(0, update, 0)  # start animation
glutMainLoop()
