import os
import subprocess
import unittest

from amaranth.build import *
from amaranth.vendor import LatticeICE40Platform
from .resources import *

__all__ = ["ICE40_HX8K_EVB_Olimex_Platform"]


class ICE40_HX8K_EVB_Olimex_Platform(LatticeICE40Platform):
    """
    iCE40HX8K-EVB is low cost development board for iCE40 FPGA family from Lattice Semiconductor, made by Olimex.
    Product page: https://www.olimex.com/Products/FPGA/iCE40/iCE40HX8K-EVB
    Schematics: https://github.com/OLIMEX/iCE40HX8K-EVB/blob/master/HARDWARE/REV-B1/iCE40HX8K-EVB_Rev_B1.pdf
    """
    device = "iCE40HX8K"
    package = "CT256"
    default_clk = "sysclk"
    resources = [
        Resource(
            "sysclk", 0, Pins("J3", dir="i"),
            Clock(1e8), Attrs(GLOBAL=True, IO_STANDARD="SB_LVCMOS")),

        *LEDResources(
            pins="M12 R16",
            attrs=Attrs(IO_STANDARD="SB_LVCMOS")
        ),  # LED1 LED2

        *ButtonResources(
            pins="K11 P13",
            attrs=Attrs(io_standard="SB_LVCMOS")
        ),  # BUT1 BUT2

        *SPIFlashResources(
            0,
            cs_n="R12", clk="R11", copi="P12", cipo="P11",
            attrs=Attrs(IO_STANDARD="SB_LVCMOS")
        ),

        SRAMResource(
            0,
            cs_n="T6", oe_n="L9", we_n="T7",
            a="N6 T1 P4 R2 N5 T2 P5 R3 R5 T3 R4 M7 N7 P6 M8 T5 R6 P8",
            d="T8 P7 N9 T9 M9 R9 K9 P9 R10 L10 P10 N10 T10 T11 T15 T14",
            attrs=Attrs(IO_STANDARD="SB_LVCMOS"),
        ),

        # UART located on the Programming connector
        UARTResource(
            0,
            rx="L11", tx="T16",
            attrs=Attrs(IO_TYPE="SB_LVCMOS", PULLMODE="UP")
        ),
    ]
    connectors = [
        Connector(name='GPIO', number='1', conn=('GPIO', '1'), io={
            #######################################################
            # GPIO1 Connector (odd pins)
            #######################################################
            # Pin  1: Supply +5V
            # Pin  3: Supply +3.3V
            'PIO3_00': 'E4',  # Pin  5: PIO3_00/IOL_1A
            'PIO3_01': 'B2',  # Pin  7: PIO3_01/IOL_1B
            'PIO3_02': 'F5',  # Pin  9: PIO3_02/IOL_2A
            'PIO3_03': 'B1',  # Pin 11: PIO3_03/IOL_2B
            'PIO3_04': 'C1',  # Pin 13: PIO3_04/IOL_3A
            'PIO3_05': 'C2',  # Pin 15: PIO3_05/IOL_3B
            'PIO3_06': 'F4',  # Pin 17: PIO3_06/IOL_4A
            'PIO3_07': 'D2',  # Pin 19: PIO3_07/IOL_4B
            'PIO3_08': 'G5',  # Pin 21: PIO3_08/IOL_5A
            'PIO3_09': 'D1',  # Pin 23: PIO3_09/IOL_5B
            'PIO3_10': 'G4',  # Pin 25: PIO3_10/IOL_6A
            'PIO3_11': 'E3',  # Pin 27: PIO3_11/IOL_6B
            'PIO3_12': 'H5',  # Pin 29: PIO3_12/IOL_7A
            'PIO3_13': 'E2',  # Pin 31: PIO3_13/IOL_7B
            'PIO3_14': 'G3',  # Pin 33: PIO3_14/IOL_8A

            #######################################################
            # GPIO1 Connector (even pins)
            #######################################################
            # Pin  2: GND
            # Pin  4: GND
            # Pin  6: EXTCLK
            # Pin  8: GND
            'PIO3_28': 'J2',  # Pin 10: PIO3_28/IOL_15A
            'PIO3_27': 'H1',  # Pin 12: PIO3_27/IOL_14B
            'PIO3_25': 'G1',  # Pin 14: PIO3_25/IOL_13B  # no PIO3_26 !
            'PIO3_24': 'J5',  # Pin 16: PIO3_24/IOL_13A
            'PIO3_23': 'H2',  # Pin 18: PIO3_23/IOL_12B
            'PIO3_22': 'J4',  # Pin 20: PIO3_22/IOL_12A
            'PIO3_21': 'G2',  # Pin 22: PIO3_21/IOL_11B
            'PIO3_20': 'H4',  # Pin 24: PIO3_20/IOL_11A
            'PIO3_19': 'F1',  # Pin 26: PIO3_19/IOL_10B
            'PIO3_18': 'H6',  # Pin 28: PIO3_18/IOL_10A
            'PIO3_17': 'F2',  # Pin 30: PIO3_17/IOL_9B
            'PIO3_16': 'H3',  # Pin 32: PIO3_16/IOL_9A
            'PIO3_15': 'F3',  # Pin 34: PIO3_15/IOL_8B
        }),

        Connector(name='EXT', number='1', conn=('EXT', '1'), io={
            #######################################################
            # EXT1 Connector (odd pins)   IOL (I/O Left) bank pins
            #######################################################
            # Pin  1: Supply +5V
            # Pin  3: Supply +3.3V
            # Pin  5: Supply +3.3V
            'PIO0_00': 'C14',  # Pin  7: PIO0_00
            'PIO0_01': 'B15',  # Pin  9: PIO0_01
            'PIO0_02': 'D13',  # Pin 11: PIO0_02
            'PIO0_03': 'B14',  # Pin 13: PIO0_03
            'PIO0_04': 'C12',  # Pin 15: PIO0_04
            'PIO0_05': 'E11',  # Pin 17: PIO0_05
            'PIO0_06': 'C13',  # Pin 19: PIO0_06
            'PIO0_07': 'A16',  # Pin 21: PIO0_07
            'PIO0_08': 'A15',  # Pin 23: PIO0_08
            'PIO0_09': 'B13',  # Pin 25: PIO0_09
            'PIO0_10': 'E10',  # Pin 27: PIO0_10
            'PIO0_11': 'C11',  # Pin 29: PIO0_11
            'PIO0_12': 'D11',  # Pin 31: PIO0_12
            'PIO0_13': 'B12',  # Pin 33: PIO0_13
            'PIO0_14': 'B10',  # Pin 35: PIO0_14
            'PIO0_15': 'B11',  # Pin 37: PIO0_15
            'PIO0_16': 'C10',  # Pin 39: PIO0_16

            #######################################################
            # EXT1 Connector (even pins)   IOL (I/O Left) bank pins
            #######################################################
            # Pin  2: GND
            # Pin  4: GND
            # Pin  6: EXTCLK
            # Pin  8: GND
            'PIO0_32': 'B7',  # Pin 10: PIO0_32
            'PIO0_31': 'C7',  # Pin 12: PIO0_31
            'PIO0_30': 'A7',  # Pin 14: PIO0_30
            'PIO0_29': 'B8',  # Pin 16: PIO0_29
            'PIO0_28': 'D8',  # Pin 18: PIO0_28
            'PIO0_27': 'B9',  # Pin 20: PIO0_27
            'PIO0_26': 'F7',  # Pin 22: PIO0_26
            'PIO0_25': 'C8',  # Pin 24: PIO0_25
            'PIO0_24': 'F9',  # Pin 26: PIO0_24
            'PIO0_23': 'A9',  # Pin 28: PIO0_23
            'PIO0_22': 'D9',  # Pin 30: PIO0_22
            'PIO0_21': 'E9',  # Pin 32: PIO0_21
            'PIO0_20': 'C9',  # Pin 34: PIO0_20
            'PIO0_19': 'D10',  # Pin 36: PIO0_19
            'PIO0_18': 'A11',  # Pin 38: PIO0_18
            'PIO0_17': 'A10',  # Pin 40: PIO0_17
        }),

        Connector(name='EXT', number='2', conn=('EXT', '2'), io={
            #######################################################
            # EXT2 Connector (odd pins)   IOR (I/O Right) bank pins
            #######################################################
            # Pin  1: Supply +5V
            # Pin  3: Supply +3.3V
            # Pin  5: Supply +3.3V
            'PIO0_33': 'B6',  # Pin  7: PIO0_33
            'PIO0_34': 'C6',  # Pin  9: PIO0_34
            'PIO0_35': 'D7',  # Pin 11: PIO0_35
            'PIO0_36': 'A6',  # Pin 13: PIO0_36
            'PIO0_37': 'D6',  # Pin 15: PIO0_37
            'PIO0_38': 'A5',  # Pin 17: PIO0_38
            'PIO0_39': 'B5',  # Pin 19: PIO0_39
            'PIO0_40': 'E6',  # Pin 21: PIO0_40
            'PIO0_41': 'B4',  # Pin 23: PIO0_41
            'PIO0_42': 'A2',  # Pin 25: PIO0_42
            'PIO0_43': 'D5',  # Pin 27: PIO0_43
            'PIO0_44': 'A1',  # Pin 29: PIO0_44
            'PIO0_45': 'C5',  # Pin 31: PIO0_45
            'PIO0_46': 'C4',  # Pin 33: PIO0_46
            'PIO0_47': 'B3',  # Pin 35: PIO0_47
            'PIO0_48': 'D4',  # Pin 37: PIO0_48
            'PIO0_49': 'E5',  # Pin 39: PIO0_49

            #######################################################
            # EXT2 Connector (even pins)   IOR (I/O Right) bank pins
            #######################################################
            # Pin  2: GND
            # Pin  4: GND
            # Pin  6: EXTCLK
            # Pin  8: GND
            'PIO1_13': 'J10',  # Pin 10: PIO1_13
            'PIO1_12': 'M16',  # Pin 12: PIO1_12
            'PIO1_11': 'K12',  # Pin 14: PIO1_11
            'PIO1_10': 'L14',  # Pin 16: PIO1_10
            'PIO1_09': 'L13',  # Pin 18: PIO1_09
            'PIO1_08': 'N16',  # Pin 20: PIO1_08
            'PIO1_07': 'L12',  # Pin 22: PIO1_07
            'PIO1_06': 'M14',  # Pin 24: PIO1_06
            'PIO1_05': 'M13',  # Pin 26: PIO1_05
            'PIO1_04': 'P16',  # Pin 28: PIO1_04
            'PIO1_03': 'P15',  # Pin 30: PIO1_03
            'PIO1_02': 'P14',  # Pin 32: PIO1_02
            'PIO1_01': 'R15',  # Pin 34: PIO1_01
            'PIO1_00': 'R14',  # Pin 36: PIO1_00
            'PIO0_51': 'C3',  # Pin 38: PIO0_51
            'PIO0_50': 'D3',  # Pin 40: PIO0_50
        }),

        Connector(name='EXT', number='3', conn=('EXT', '3'), io={
            #######################################################
            # EXT3 Connector (odd pins)   IOT (I/O Top) bank pins
            #######################################################
            # Pin  1: Supply +5V
            # Pin  3: Supply +3.3V
            # Pin  5: Supply +3.3V
            'PIO1_14': 'M15',  # Pin  7: PIO1_14
            'PIO1_15': 'J11',  # Pin  9: PIO1_15
            'PIO1_16': 'L16',  # Pin 11: PIO1_16
            'PIO1_17': 'K13',  # Pin 13: PIO1_17
            'PIO1_18': 'K14',  # Pin 15: PIO1_18
            'PIO1_19': 'J15',  # Pin 17: PIO1_19
            'PIO1_20': 'K15',  # Pin 19: PIO1_20
            'PIO1_21': 'K16',  # Pin 21: PIO1_21
            'PIO1_22': 'J14',  # Pin 23: PIO1_22
            'PIO1_23': 'J12',  # Pin 25: PIO1_23
            'PIO1_24': 'J13',  # Pin 27: PIO1_24
            'PIO1_25': 'J16',  # Pin 29: PIO1_25
            'PIO1_26': 'H13',  # Pin 31: PIO1_26
            'PIO1_27': 'H11',  # Pin 33: PIO1_27
            'PIO1_28': 'H16',  # Pin 35: PIO1_28
            'PIO1_29': 'H14',  # Pin 37: PIO1_29
            'PIO1_30': 'G16',  # Pin 39: PIO1_30

            #######################################################
            # EXT3 Connector (even pins)   IOT (I/O Top) bank pins
            #######################################################
            # Pin  2: GND
            # Pin  4: GND
            # Pin  6: EXTCLK
            # Pin  8: GND
            'PIO1_46': 'E14',  # Pin 10: PIO1_46
            'PIO1_45': 'F11',  # Pin 12: PIO1_45
            'PIO1_44': 'D15',  # Pin 14: PIO1_44
            'PIO1_43': 'F12',  # Pin 16: PIO1_43
            'PIO1_42': 'F14',  # Pin 18: PIO1_42
            'PIO1_41': 'G12',  # Pin 20: PIO1_41
            'PIO1_40': 'D16',  # Pin 22: PIO1_40
            'PIO1_39': 'G13',  # Pin 24: PIO1_39
            'PIO1_38': 'E16',  # Pin 26: PIO1_38
            'PIO1_37': 'G14',  # Pin 28: PIO1_37
            'PIO1_36': 'F15',  # Pin 30: PIO1_36
            'PIO1_35': 'G11',  # Pin 32: PIO1_35
            'PIO1_34': 'F16',  # Pin 34: PIO1_34
            'PIO1_33': 'G10',  # Pin 36: PIO1_33
            'PIO1_32': 'G15',  # Pin 38: PIO1_32
            'PIO1_31': 'H12',  # Pin 40: PIO1_31
        }),

        Connector(name='EXT', number='4', conn=('EXT', '4'), io={

            #######################################################
            # EXT4 Connector (odd pins)   Mixed IOT (I/O Top), IOL (I/O Left), IOR (I/O Right), and IOB (I/O Bottom) bank pins
            #######################################################
            # Pin  1: Supply +5V
            # Pin  3: Supply +3.3V
            # Pin  5: Supply +3.3V
            'PIO1_47': 'C16',  # Pin  7: PIO1_47
            'PIO1_48': 'F13',  # Pin  9: PIO1_48
            'PIO1_49': 'B16',  # Pin 11: PIO1_49
            'PIO1_50': 'E13',  # Pin 13: PIO1_50
            'PIO2_51': 'D14',  # Pin 15: PIO2_51
            'PIO2_37': 'M11',  # Pin 17: PIO2_37
            'PIO2_38': 'T13',  # Pin 19: PIO2_38
            'PIO2_39': 'N12',  # Pin 21: PIO2_39
            'PIO2_42': 'M12',  # Pin 23: PIO2_42  # onboard LED1
            'PIO2_43': 'R16',  # Pin 25: PIO2_43  # onboard LED2
            'PIO3_29': 'J1',  # Pin 27: PIO3_29
            'PIO3_30': 'K1',  # Pin 29: PIO3_30
            'PIO3_31': 'K3',  # Pin 31: PIO3_31
            'PIO3_32': 'L4',  # Pin 33: PIO3_32
            'PIO3_33': 'L1',  # Pin 35: PIO3_33
            'PIO3_34': 'K4',  # Pin 37: PIO3_34
            'PIO3_35': 'M1',  # Pin 39: PIO3_35

            #######################################################
            # EXT4 Connector (even pins)   Mixed IOT (I/O Top), IOL (I/O Left), IOR (I/O Right), and IOB (I/O Bottom) bank pins
            #######################################################
            # Pin  2: GND
            # Pin  4: GND
            # Pin  6: EXTCLK
            # Pin  8: GND
            'PIO3_51': 'N4',  # Pin 10: PIO3_51
            'PIO3_50': 'R1',  # Pin 12: PIO3_50
            'PIO3_49': 'M5',  # Pin 14: PIO3_49
            'PIO3_48': 'P2',  # Pin 16: PIO3_48
            'PIO3_47': 'M4',  # Pin 18: PIO3_47
            'PIO3_46': 'P1',  # Pin 20: PIO3_46
            'PIO3_45': 'N3',  # Pin 22: PIO3_45
            'PIO3_44': 'L5',  # Pin 24: PIO3_44
            'PIO3_43': 'M3',  # Pin 26: PIO3_43
            'PIO3_42': 'M6',  # Pin 28: PIO3_42
            'PIO3_41': 'N2',  # Pin 30: PIO3_41
            'PIO3_40': 'L7',  # Pin 32: PIO3_40
            'PIO3_39': 'M2',  # Pin 34: PIO3_39
            'PIO3_38': 'K5',  # Pin 36: PIO3_38
            'PIO3_37': 'L3',  # Pin 38: PIO3_37
            'PIO3_36': 'L6',  # Pin 40: PIO3_36

        }),
    ]

    def toolchain_program(self, products, name):
        iceprog = os.environ.get("ICEPROG", "iceprog")
        with products.extract("{}.bin".format(name)) as bitstream_filename:
            # TODO: this should be factored out and made customizable
            subprocess.check_call([iceprog, "-S", bitstream_filename])


class TestCase(unittest.TestCase):
    def test_smoke(self):
        from .test.blinky import Blinky
        ICE40_HX8K_EVB_Olimex_Platform().build(Blinky(), do_build=False)


if __name__ == "__main__":
    from .test.blinky import Blinky

    ICE40_HX8K_EVB_Olimex_Platform().build(Blinky(), do_program=True)
