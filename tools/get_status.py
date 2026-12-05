#!/usr/bin/env python3
#######################################################################
# 获取状态
# Copyright (C) 2025  Xu Ruijun
#
# This program is free software: you can redistribute it and/or modify
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <https://www.gnu.org/licenses/>.
#######################################################################
import time
import pymodbus
from pymodbus.client import ModbusSerialClient
from dev_address import addr_dict


#移除以下注释显示pymodbus调试信息
#pymodbus.logging.pymodbus_apply_logging_config("DEBUG")

ADDR_LED = 0x0000

client = ModbusSerialClient('/dev/ttyUSB0',
                            baudrate=250000,
                            bytesize=8,
                            parity='N',
                            timeout=0.1)

print('读取当前亮度')
print(client.read_holding_registers(address=ADDR_LED, **addr_dict).registers)
print()

print('读取电压电流')
print(client.read_input_registers(address=0x0010, count=2, **addr_dict).registers)
print()

print('读取触发记录')
#测试发现一次性读取16个寄存器会导致后续读取数据发生变化，可能是缓冲区溢出
#resp = client.read_input_registers(address=0x0020, count=16, **addr_dict)
#print(resp.registers)
print('ID, count, last_ms')
for i in range(4):
    resp = client.read_input_registers(address=0x0020+i*4, count=4, **addr_dict)
    count = resp.registers[0] + (resp.registers[1]<<16)
    last_ms = resp.registers[2] + (resp.registers[3]<<16)
    print(f'{i}, {count}, {last_ms}')
