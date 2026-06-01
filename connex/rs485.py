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

client.write_coil(0x1001, False, device_id=1)

# Read 2 registers starting at 0x300B
rr = client.read_holding_registers(address=0x1001 - 1, count=2, device_id=device_id)

#if rr.isError():
#    raise RuntimeError(rr)

#registers = rr.registers

#cc = client.write_coil(0x1001 - 1, True, device_id=device_id)
#cc = client.write_registers(address=0x1001 - 1, value=1, device_id=device_id)

#print(cc)
#decoder = BinaryPayloadDecoder.fromRegisters(
#    registers,
#    byteorder=Endian.Big,
#    wordorder=Endian.Big
#)
#
#speed_rpm = decoder.decode_32bit_float()
#print(f"Pump speed: {speed_rpm:.2f} rpm")

client.close()
print("Disconnected")
