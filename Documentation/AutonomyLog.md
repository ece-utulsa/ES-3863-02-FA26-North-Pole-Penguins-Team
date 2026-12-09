## To run MAVProxy
``` source ~/mavproxy-venv/bin/active ```

## SIK Radio id:
- when plugged into PC 2: ```../../ttyUSB0```
- or use ```/dev/serial/by-id/...```

## PC 2 IP Adress: 
```192.168.1.240/24```

## Quickstart
```mavproxy.py --master=/dev/ttyUSB0```

## To check QGC Baud Rate: 
- Normally, MAVProxy autodetects baud rate
- Check QGC Baud Rate: Application Settings → Comm Links.
- To set baud rate: ```mavproxy.py --master=/dev/ttyUSB0 --baudrate=57600```