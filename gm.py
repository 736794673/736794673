import datetime,base64
time = []
plaintext='Y073915051'
cla='D'#A1天，B1周，C一月，D永久
time.append(datetime.datetime.now().strftime('%Y'))
time.append(datetime.datetime.now().strftime('%m'))
time.append(datetime.datetime.now().strftime('%d'))
time.append(datetime.datetime.now().strftime('%d'))
p = plaintext[::-1] + ":" + cla + (datetime.datetime.now().strftime('%Y%m%d%H'))[::-1]
msg = base64.b64encode(p.encode()).decode()
print(msg)
