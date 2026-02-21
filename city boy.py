import pyautogui
from time import sleep

pyautogui.press("win")
sleep(1)
pyautogui.write("bloco de notas")
sleep(1)
pyautogui.press("enter")
sleep(2)
pyautogui.write("city boy")
sleep(2)
pyautogui.hotkey('ctrl', 'shift', "s")
sleep(2)
pyautogui.write("cityboy")
sleep(2)
pyautogui.press("enter")
sleep(2)
pyautogui.hotkey('alt', 'f4')