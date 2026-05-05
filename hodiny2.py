import tkinter as tk, math, datetime as dt

win = tk.Tk()
win.title('Hodiny')

velkost = 800
s1 = velkost/2
s2 = velkost/2
kratka_ruc = 75   
dlha_ruc = 150
hrubka_h = 3
hrubka_s = 1

canvas = tk.Canvas(win, width=velkost, height=velkost, bg='white')
canvas.pack()

canvas.create_oval(240, 240, 560, 560)
for i in range(1, 13):
    x = s1 + 170 * math.cos(math.radians(i * 30 - 90))
    y = s2 + 170 * math.sin(math.radians(i * 30 - 90))
    canvas.create_text(x, y, font='Times 15 italic bold', text=i)

r_hodina = canvas.create_line(s1, s2, s1, s2, width=hrubka_h, fill='black')
r_minuta = canvas.create_line(s1, s2, s1, s2, width=hrubka_h, fill='black')
r_sekunda = canvas.create_line(s1, s2, s1, s2, width=hrubka_s, fill='red')

def draw(): 
    cas = dt.datetime.now()

    u_sek = math.radians(cas.second * 6 - 90)
    u_min = math.radians(cas.minute * 6 - 90)
    u_hod = math.radians(cas.hour * 30 + cas.minute * 0.5 - 90)

    canvas.coords(r_sekunda, s1, s2, s1 + dlha_ruc * math.cos(u_sek), s2 + dlha_ruc * math.sin(u_sek))
    canvas.coords(r_minuta, s1, s2, s1 + dlha_ruc * math.cos(u_min), s2 + dlha_ruc * math.sin(u_min))
    canvas.coords(r_hodina, s1, s2, s1 + kratka_ruc * math.cos(u_hod), s2 + kratka_ruc * math.sin(u_hod))

    canvas.after(1000, draw)

draw()
win.mainloop()