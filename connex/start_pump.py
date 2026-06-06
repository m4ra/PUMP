import time
from pymodbus.client import ModbusSerialClient
#from pymodbus.payload import BinaryPayloadDecoder
#from pymodbus.constants import Endian
import struct

client = ModbusSerialClient(
    port="/dev/ttyACM0",
    baudrate=9600,
    parity="N",
    stopbits=1,
    bytesize=8,
    timeout=1
)

print("Is it connected?")
if client.connected:
    client.close()
    print("Disconnected")
if not client.connect():
    raise RuntimeError("Failed to connect to RS485 adapter")
else:
    print("Connected")

device_id = 1

speed = 100.0  # speed
raw = struct.pack('>f', speed)              # big-endian float
reg1, reg2 = struct.unpack('>HH', raw)      # two 16-bit registers

client.write_register(0x3001, reg1, device_id=device_id)
client.write_register(0x3002, reg2, device_id=device_id)

# start the pump
client.write_coil(0x1001, True, device_id=device_id)
client.write_coil(0x1002, True, device_id=device_id)

# Read 2 registers starting at 0x300B
#rr = client.read_holding_registers(address=0x300B, count=2, device_id=device_id)
#
#if rr.isError():
#    raise RuntimeError(rr)

client.close()
print("Disconnected")
