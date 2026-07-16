hour = float(input('hour = '))
rate =float(input('rate = '))

if hour <= 40:
    gross-pay = hour * rate
else:
    regular-pay = 40 * rate
    overtimehour = hour-40
    overtime-pay = overtimehour * (rate * 1.5)
    gross-pay = regular-pay +  overtime-pay