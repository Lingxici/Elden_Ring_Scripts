from pynput.keyboard import Controller, Key, Listener
import time

kb = Controller()
running = True


def on_press(key):
    global running
    try:
        if key == Key.f7:
            print("停止脚本")
            running = False
            return False  # 停止监听
    except AttributeError:
        pass


def run_cycle():
    # 向前走
    kb.press('w')
    time.sleep(2)
    kb.release('w')
    time.sleep(0.2)

    # 按 0 左转视角
    kb.press('0')
    time.sleep(0.23)     # ← 你刚刚确认的完美时长
    kb.release('0')
    time.sleep(0.2)

    # 再向前走
    kb.press('w')
    time.sleep(3.4)
    kb.release('w')
    time.sleep(1)

    # 战技
    kb.press('0')
    time.sleep(0.02)
    kb.release('0')
    kb.press('w')
    time.sleep(0.01)
    kb.release('w')
    kb.press('q')
    time.sleep(0.1)
    kb.release('q')
    time.sleep(7)

    # 回赐福
    kb.press('m')
    time.sleep(0.1)
    kb.release('m')
    time.sleep(1)
    kb.press('f')
    time.sleep(0.1)
    kb.release('f')
    time.sleep(0.5)
    kb.press('e')
    time.sleep(0.1)
    kb.release('e')
    time.sleep(0.5)
    kb.press('e')
    time.sleep(0.1)
    kb.release('e')


print("⚠️  5 秒后开始，切到游戏窗口")
time.sleep(5)

with Listener(on_press=on_press) as listener:
    while running:
        run_cycle()
        time.sleep(6)  # 每轮之间留一点缓冲

print("🛑 脚本已完全停止")