from vgamepad import VX360Gamepad
import time

gp = VX360Gamepad()

# 按钮常量（新版本标准）
A = 0x1000
B = 0x2000
X = 0x4000
Y = 0x8000
LB = 0x0100
RB = 0x0200
START = 0x0010
BACK = 0x0020

# 摇杆极值
MAX = 32767

def walk_forward(seconds):
    gp.left_joystick(x_value=0, y_value=MAX)
    gp.update()
    time.sleep(seconds)
    gp.left_joystick(x_value=0, y_value=0)
    gp.update()

def turn_left(duration):
    gp.right_joystick(x_value=-MAX, y_value=0)
    gp.update()
    time.sleep(duration)
    gp.right_joystick(x_value=0, y_value=0)
    gp.update()

def press_button(btn):
    gp.press_button(btn)
    gp.update()
    time.sleep(0.1)
    gp.release_button(btn)
    gp.update()

def press_lt():
    """按 LT（左扳机）"""
    gp.left_trigger(value=255)
    gp.update()
    time.sleep(0.1)
    gp.left_trigger(value=0)
    gp.update()

# ========== 主循环 ==========
print("⚠️  5 秒后开始后台刷（Elden Ring 手柄版）")
time.sleep(5)

while True:
    # 向前走
    walk_forward(2)
    time.sleep(0.2)

    # 3. 左转视角
    turn_left(0.32)
    time.sleep(0.2)

    # 4. 再向前走
    walk_forward(3.4)
    time.sleep(1)

    # 5. 放战技（LT）
    press_lt()
    time.sleep(5)

    # 6. 回赐福
    press_button(BACK)      # 打开地图
    time.sleep(1)
    press_button(Y)         # Y → 快速传送列表
    time.sleep(0.5)
    press_button(A)         # A → 选择最近点
    time.sleep(0.5)
    press_button(A)         # A → 确认传送

    print("✅ 一轮完成，继续下一轮...")