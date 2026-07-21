from machine import I2C, Pin
from time import sleep
from pico_i2c_lcd import I2cLcd
import bmp180

i2c_lcd = I2C(0, sda=Pin(0), scl=Pin(1), freq=400000)
i2c_bmp = I2C(1, sda=Pin(6), scl=Pin(7), freq=400000)

I2C_LCD_ADDR = i2c_lcd.scan()[0]
lcd = I2cLcd(i2c_lcd, I2C_LCD_ADDR, 2, 16)

bmp = bmp180.BMP180(i2c_bmp)

buzzer = Pin(16, Pin.OUT)

# PIR settings
PIR_PIN = 17          # <-- change to your PIR signal pin
pir = Pin(PIR_PIN, Pin.IN)

while True:
    try:
        pir_motion = pir.value()  # 1 when motion detected (typical)
        temp = bmp.temperature

        # Display temperature (centered)
        line = f"Temp: {temp:.1f} C"
        pad = max((16 - len(line)) // 2, 0)
        lcd.clear()
        lcd.move_to(pad, 0)
        lcd.putstr(line)

        # Optional second line: motion status
        # cd.move_to(0, 1)
        #lcd.putstr("MOTION" if pir_motion else "NO MOTION")

        # Buzzer logic:
        # Turn buzzer ON if PIR detects motion OR temp is out of range.
        if pir_motion or temp < 18 or temp > 33:
            buzzer.on()
        else:
            buzzer.off()

        sleep(0.5)

    except Exception as e:
        lcd.clear()
        lcd.putstr("Sensor Error!")
        buzzer.off()
        print("Error:", e)
        sleep(2)
