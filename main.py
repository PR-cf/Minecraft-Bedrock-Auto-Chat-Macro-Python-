from tkinter import *
from pyautogui import press, typewrite, hotkey
from time import sleep
from pygame import mixer
from threading import Thread
from pyperclip import copy
from random import choice

with open('gambling.txt', encoding = 'utf-8') as gb:
    gambling = [i for i in gb.readlines()]
    
with open('trading.txt', encoding = 'utf-8') as td:
    trading = [i for i in td.readlines()]
    
with open('utility.txt', encoding = 'utf-8') as ut:
    utility = [i for i in ut.readlines()]

def send(text, channel=' '):
    copy('%s&0[使用PR_BOT發送]\n' % text)
    press('t')
    sleep(0.5)
    typewrite(f'{channel}')
    sleep(0.5)
    hotkey('ctrl', 'v')
    sleep(0.5)
    press('enter')

def run(mod=''):
    global stop
    if mod == 'stop':
        stop = True
        return
    try:
        if CD.get() < 600:
            error.set('冷卻需大於600')
            return
    except Exception:
        error.set('請輸入整數')
        return
    Thread(target = message_loop, daemon = True).start()

def message_loop():
    global stop, gb, td, ut
    stop = False
    while not stop:
        error.set('準備發送廣告...')
        mixer.music.load('ring.mp3')
        mixer.music.play(1)
        #刷新文字
        with open('gambling.txt', encoding = 'utf-8') as g:
            gambling = [i for i in g.readlines()]
            
        with open('trading.txt', encoding = 'utf-8') as t:
            trading = [i for i in t.readlines()]
    
        with open('utility.txt', encoding = 'utf-8') as u:
            utility = [i for i in u.readlines()]
        sleep(5)
        if stop: break
        if gb.get(): send(choice(gambling), '%')
        sleep(0.5)
        if td.get(): send(choice(trading), '$')
        sleep(0.5)
        if ut.get(): send(choice(utility), '!')
        for i in range(int(CD.get())):
            if stop: break
            error.set(f'{i}/{CD.get()}')
            sleep(1)
    error.set('已停止')
    
if __name__ == '__main__':
    mixer.init() #pygame
    stop = True
    win = Tk()
    win.title('PR_BOT')
    win.resizable(False, False)
    win.config(bg = 'gray')
    font = ('', 15, 'bold')
    gb = BooleanVar() #抽獎頻道
    td = BooleanVar() #交易頻道
    ut = BooleanVar() #設施頻道
    CD = IntVar()
    CD.set(600)
    error = StringVar()
    error.set('早安呀~')
    Label(win, text = '冷卻：', font = font, bg = 'gray', fg = 'white')\
               .grid(row=0, column=1, padx = 5, sticky='w')
    Entry(win, textvariable=CD, font = font, width = 6,\
          bg = 'gray', fg = 'white')\
               .grid(row=0, column=2, pady=5, sticky='w')
    Label(win, textvariable = error, fg = 'firebrick', font = font, bg = 'gray')\
               .grid(row = 1, column = 1, columnspan = 2)
    Button(win, command=run, text='開始', font=font, bg='moccasin', fg='dimgray', pady=0)\
                .grid(row = 2, column = 1, padx = 5, sticky='e')
    Button(win, command=lambda: run('stop'), text='停止', font=font,\
           bg='moccasin', fg='dimgray', pady=0)\
                .grid(row = 2, column = 2, padx = 5, sticky='w')
    Checkbutton(win, text='抽獎', font=('', 15, ''), bg='gray', variable=gb, pady=15)\
                     .grid(row = 0, column = 0)
    Checkbutton(win, text='交易', font=('', 15, ''), bg='gray', variable=td, pady=15)\
                     .grid(row = 1, column = 0)
    Checkbutton(win, text='設施', font=('', 15, ''), bg='gray', variable=ut, pady=15)\
                     .grid(row = 2, column = 0)
    win.mainloop()
