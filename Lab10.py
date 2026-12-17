import asyncio
import shelve
from bleak import BleakScanner
from time import strftime, gmtime, sleep



KNOWN_DEVICES = {
#     "JBL Tune 520BT-LE-1": "2E4C301A-FF8F-692F-E945-01D27DBCD839",
#     "JBL Tune 520BT-LE-2": "63971F11-682D-CF9F-6927-B40D1461895F"
    "VIZIO Mobile App": "F7:2B:6B:A7:90:0B",
    "B100-3936637": "84:C6:92:97:49:36"
}


import shelve

def log_devices(devices):
    with shelve.open( "device_log" ) as db:
        for name, address in devices.items():
            key = name + '_' + address
            formatted_time = strftime( "%Y-%m-%d %H:%M:%S", gmtime())
            if key in db:
                time_list = db[key]
                time_list.append(formatted_time)
                db[key] = time_list
            else:
                db[key] = [formatted_time]
    print( "Logged devices in the shelf database." )

async def check_for_known_devices():
    devices = await BleakScanner.discover()
    nearby_known_devices = {}

    for device in devices:
        if device.address in KNOWN_DEVICES.values():
            device_name = [name for name, addr in KNOWN_DEVICES.items() if addr == device.address][0]
            print(f"{device_name} is nearby!")
            nearby_known_devices[device_name] = device.address

    return nearby_known_devices

async def scan_for_devices():
    print("Scanning for Bluetooth devices...")
    devices = await BleakScanner.discover(timeout=10.0)
    for device in devices:
        print(f"Device Name: {device.name}, Address: {device.address} {device.details}")
    return devices


async def scan():
    nearby_devices = await check_for_known_devices()
    if nearby_devices:
        log_devices( nearby_devices )
    else:
        print( "No known devices nearby." )


def main():
    # asyncio.run( scan_for_devices() )
    while True:
        print("Scanning...")
        asyncio.run( scan() )
        print("sleeping till next loop...")
        sleep(15)
        print("Verifying log...")
        with shelve.open( "device_log" ) as db:
            for name, address in db.items():
                print( f"{name}: {address}" )

if __name__ == '__main__':
    main()


# asyncio.run(scan_for_devices())
asyncio.run(check_for_known_devices())



