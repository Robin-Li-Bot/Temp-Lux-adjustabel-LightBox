#导入显示屏幕驱动库
from ST7735 import TFT
#导入字体
from sysfont import sysfont

from EC11 import EC11
from EC11T import EC11T
from lux_cal import bl_duty_cal

#导入SPI、PIN、PWM
from machine import SPI, Pin, PWM 
import time
import math

# Pin T_A
EC11_T_A = 14
# Pin T_B
EC11_T_B = 15
# Button T_SW
EC11_T_SW = 10

# Pin LUX_A
EC11_BL_A = 24
# Pin LUX_B
EC11_BL_B = 13
# Button LUX_SW
EC11_BL_SW = 23



# PWM_C output Pin
C_PWM_pin = 11
C_PWM_duty = 0

# PWM_G output Pin
W_PWM_pin = 6
W_PWM_duty = 0

# PWM_IN output Pin
IN_PWM_pin = 12
IN_PWM_duty = 0

#TEMP EC11T初始化，
TEMP_encoder = EC11T(EC11_T_A, EC11_T_B, EC11_T_SW, value_limit=(0, 4))
temp_counter = 2

temp_list = ['A', 'TL84', 'CWF', 'D50', 'D65']
# 色温对应颜色: A(2850K) TL84(4000K) CWF(4150K) D50(5000K) D65(6500K)
temp_colors = [
    TFT.color(255, 160,  50),   # A:     2850K 暖橙黄
    TFT.color(255, 210, 140),   # TL84:  4000K 暖白偏黄
    TFT.color(255, 225, 180),   # CWF:   4150K 冷白
    TFT.color(255, 240, 220),   # D50:   5000K 日光白
    TFT.color(200, 225, 255),   # D65:   6500K 冷蓝白
]

#Lux EC11初始化，
Lux_encoder = EC11(EC11_BL_A, EC11_BL_B, EC11_BL_SW, value_limit=(0, 1000))
lux_counter = 10
cool_counter = 4
warm_counter = 11
cool_pwm_duty = cool_counter*20
warm_pwm_duty = warm_counter*20

#PWM口初始化
warm_pin = PWM(Pin(W_PWM_pin))
warm_pin.freq(20000)
warm_pin.duty_u16(warm_pwm_duty)

cool_pin = PWM(Pin(C_PWM_pin))
cool_pin.freq(30000)
cool_pin.duty_u16(cool_pwm_duty)

#LCD屏幕控制管脚
sck_pin = 18
mosi_pin = 19
lcd_ds_pin = 21
lcd_reset_pin = 22
lcd_cs_pin = 17
#SPI及显示屏初始化，SPI1，速率20MHz，SPI模式0，SCK管教10,MISO 11,MISO NONE
spi = SPI(0, baudrate=40000000, polarity=0, phase=0,sck=Pin(sck_pin), mosi=Pin(mosi_pin), miso=None)
#创建 TFT 显示屏对象并指定控制引脚,21：DC/RS,22：RESET 引脚（硬件复位）18：CS 引脚（片选信号）
tft=TFT(spi,lcd_ds_pin,lcd_reset_pin,lcd_cs_pin)
#初始化显示屏
tft.initr()
#设置颜色顺序为 RGB 模式：rgb,False为BGR
tft.rgb(True)
#显示屏全屏填充黑色
tft.fill(TFT.BLACK)
 
#LCD显示刷新子程序 - 仅用黑方块擦除并刷新变化行
def draw_temp():
    tft.fillrect((0, 0), (128, 48), TFT.BLACK)
    tft.text((0, 0), str(temp_list[temp_counter]), temp_colors[temp_counter], sysfont, (1, 1), nowrap=True)

def draw_lux():
    tft.fillrect((0, 48), (128, 58), TFT.BLACK)
    tft.text((0, 58), str(lux_counter), TFT.color(50, 255, 50), sysfont, (1, 1), nowrap=True)

def draw_lux_label():
    tft.text((0, 106), 'Lux', TFT.color(50, 255, 50), sysfont, (1, 1), nowrap=True)

#初始全屏显示
tft.fill(TFT.BLACK)
draw_temp()
draw_lux()
draw_lux_label()

while True:
    new_lux = Lux_encoder.read()
    new_temp = TEMP_encoder.read()
    lux_changed = lux_counter != new_lux
    temp_changed = temp_counter != new_temp

    if lux_changed or temp_changed:
        lux_counter = new_lux
        temp_counter = new_temp
        print("lux counter\t{}".format(lux_counter))
        print(temp_list[temp_counter])
        warm_counter, cool_counter = bl_duty_cal(temp_counter, lux_counter)
        cool_pwm_duty = int(cool_counter*20)
        print("cool pwm duty\t{}".format(cool_pwm_duty))
        warm_pwm_duty = int(warm_counter*20)
        print("warm pwm duty\t{}".format(warm_pwm_duty))
        warm_pin.duty_u16(warm_pwm_duty)
        cool_pin.duty_u16(cool_pwm_duty)

        if temp_changed:
            draw_temp()
        if lux_changed:
            draw_lux()

        time.sleep_ms(10)
    
