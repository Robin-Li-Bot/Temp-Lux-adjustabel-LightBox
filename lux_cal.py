# 照度分量计算模块 - bl_duty_cal
# 根据色温类型和照度值计算暖光/冷光 PWM 占空比

def bl_duty_cal(temp_counter, lux_counter):
    cool_lux_counter = 0
    warm_lux_counter = 0

    # A光分量计算
    if temp_counter == 0:
        warm_lux_counter = lux_counter

    # TL84分量光计算
    elif temp_counter == 1:
        warm_lux_counter = lux_counter * 0.523

    # CWF分量光计算
    elif temp_counter == 2:
        warm_lux_counter = lux_counter * 0.48

    # D50分量光计算
    elif temp_counter == 3:
        warm_lux_counter = lux_counter * 0.26

    # D65光计算
    elif temp_counter == 4:
        warm_lux_counter = 0

    cool_lux_counter = lux_counter - warm_lux_counter

    print("cool lux counter\t{}".format(cool_lux_counter))
    print("warm lux counter\t{}".format(warm_lux_counter))

    # 暖光 PWM 占空比计算 (warm_lux_counter -> warm_counter)
    if warm_lux_counter >= 750:
        warm_counter = warm_lux_counter * 2.4
    elif warm_lux_counter >= 580:
        warm_counter = warm_lux_counter * 2.42
    elif warm_lux_counter >= 500:
        warm_counter = warm_lux_counter * 2.44
    elif warm_lux_counter >= 450:
        warm_counter = warm_lux_counter * 2.45
    elif warm_lux_counter >= 385:
        warm_counter = warm_lux_counter * 2.465
    elif warm_lux_counter >= 320:
        warm_counter = warm_lux_counter * 2.49
    elif warm_lux_counter >= 260:
        warm_counter = warm_lux_counter * 2.516
    elif warm_lux_counter >= 200:
        warm_counter = warm_lux_counter * 2.55
    elif warm_lux_counter >= 160:
        warm_counter = warm_lux_counter * 2.58
    elif warm_lux_counter >= 120:
        warm_counter = warm_lux_counter * 2.63
    elif warm_lux_counter >= 80:
        warm_counter = warm_lux_counter * 2.69
    elif warm_lux_counter >= 45:
        warm_counter = warm_lux_counter * 2.77
    elif warm_lux_counter >= 25:
        warm_counter = warm_lux_counter * 2.83
    elif warm_lux_counter >= 15:
        warm_counter = warm_lux_counter * 2.87
    elif warm_lux_counter >= 10:
        warm_counter = warm_lux_counter * 2.8
    elif warm_lux_counter >= 8:
        warm_counter = warm_lux_counter * 2.7
    elif warm_lux_counter >= 6:
        warm_counter = warm_lux_counter * 2.5
    elif warm_lux_counter >= 5:
        warm_counter = warm_lux_counter * 2.3
    elif warm_lux_counter >= 4:
        warm_counter = warm_lux_counter * 2.1
    elif warm_lux_counter >= 3:
        warm_counter = warm_lux_counter * 1.7
    elif warm_lux_counter >= 2.5:
        warm_counter = warm_lux_counter * 1.1
    else:
        warm_counter = warm_lux_counter * 0.6

    # 冷光 PWM 占空比计算 (cool_lux_counter -> cool_counter)
    if cool_lux_counter >= 865:
        cool_counter = cool_lux_counter * 2.305
    elif cool_lux_counter >= 810:
        cool_counter = cool_lux_counter * 2.307
    elif cool_lux_counter >= 740:
        cool_counter = cool_lux_counter * 2.312
    elif cool_lux_counter >= 660:
        cool_counter = cool_lux_counter * 2.318
    elif cool_lux_counter >= 580:
        cool_counter = cool_lux_counter * 2.323
    elif cool_lux_counter >= 460:
        cool_counter = cool_lux_counter * 2.343
    elif cool_lux_counter >= 380:
        cool_counter = cool_lux_counter * 2.373
    elif cool_lux_counter >= 320:
        cool_counter = cool_lux_counter * 2.391
    elif cool_lux_counter >= 280:
        cool_counter = cool_lux_counter * 2.412
    elif cool_lux_counter >= 240:
        cool_counter = cool_lux_counter * 2.43
    elif cool_lux_counter >= 145:
        cool_counter = cool_lux_counter * 2.475
    elif cool_lux_counter >= 60:
        cool_counter = cool_lux_counter * 2.557
    elif cool_lux_counter >= 22:
        cool_counter = cool_lux_counter * 2.575
    elif cool_lux_counter >= 16:
        cool_counter = cool_lux_counter * 2.43
    elif cool_lux_counter >= 13:
        cool_counter = cool_lux_counter * 2.3
    elif cool_lux_counter >= 11:
        cool_counter = cool_lux_counter * 2.185
    elif cool_lux_counter >= 10:
        cool_counter = cool_lux_counter * 2.07
    elif cool_lux_counter >= 8.5:
        cool_counter = cool_lux_counter * 1.93
    elif cool_lux_counter >= 7:
        cool_counter = cool_lux_counter * 1.65
    elif cool_lux_counter >= 6.5:
        cool_counter = cool_lux_counter * 1.42
    elif cool_lux_counter >= 6:
        cool_counter = cool_lux_counter * 1.23
    elif cool_lux_counter >= 5.5:
        cool_counter = cool_lux_counter * 1.11
    elif cool_lux_counter >= 5:
        cool_counter = cool_lux_counter * 1
    elif cool_lux_counter >= 4:
        cool_counter = cool_lux_counter * 0.7
    else:
        cool_counter = cool_lux_counter * 0.35

    return warm_counter, cool_counter
