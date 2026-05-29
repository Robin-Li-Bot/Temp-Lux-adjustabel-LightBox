from machine import Pin
import time


class EC11:
    def __init__(self, s1_pin, s2_pin, key_pin, value_limit=(0, 1000)):
        # 优先级irq_key > irq_fall >= irq_rise
        self.s1 = Pin(s1_pin, Pin.IN)
        self.s2 = Pin(s2_pin, Pin.IN)
        self.key = Pin(key_pin, Pin.IN)
        self.value = value_limit
        self.s1.irq(handler=self.s1_fall, trigger=Pin.IRQ_FALLING)
        self.key.irq(handler=self.button, trigger=Pin.IRQ_FALLING)
        
        self.counter = 10
        self.flag = 0
        self.s2_level = self.s2.value()
    
    def s1_fall(self, pin): # 必须传入两个参数
        if self.s2.value():
            self.s2_level = 1
        else:
            self.s2_level = 0
        self.s1.irq(handler=self.s1_rise, trigger=Pin.IRQ_RISING)
    
    def s1_rise(self, pin):
        if self.s2_level and self.s2.value()==0:
            self.counter += 1
        elif self.s2_level==0 and self.s2.value():
            self.counter -= 1
        self.s1.irq(handler=self.s1_fall, trigger=Pin.IRQ_FALLING)
        
            
    def button(self, pin): # 在此配置旋转编码器按键的功能
        time.sleep_ms(20)
        if self.counter  == 1000:
            self.counter = 20
        else:
            self.counter += 100
    
    def read(self):
        if self.counter < self.value[0]:
            self.counter = self.value[0]
        elif self.counter > self.value[1]:
            self.counter = self.value[1]
        return self.counter

