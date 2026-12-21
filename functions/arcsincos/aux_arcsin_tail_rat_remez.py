"""
################################################################################
#                                   LICENSE                                    #
################################################################################
#   This file is part of libtmpl_data.                                         #
#                                                                              #
#   libtmpl_data is free software: you can redistribute it and/or modify it    #
#   under the terms of the GNU General Public License as published by          #
#   the Free Software Foundation, either version 3 of the License, or          #
#   (at your option) any later version.                                        #
#                                                                              #
#   libtmpl_data is distributed in the hope that it will be useful,            #
#   but WITHOUT ANY WARRANTY; without even the implied warranty of             #
#   MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the              #
#   GNU General Public License for more details.                               #
#                                                                              #
#   You should have received a copy of the GNU General Public License          #
#   along with libtmpl_data.  If not, see <https://www.gnu.org/licenses/>.     #
################################################################################
#   Purpose:                                                                   #
#       Computes the rational Remez coefficients for (asin(x) - x) / x^3.      #
################################################################################
#   Author: Ryan Maguire                                                       #
#   Date:   December 21, 2026.                                                 #
################################################################################
"""

# Algorithm for computing Remez coefficients given here.
import tmpld.remez

# Auxiliary arcsin function found here.
from asin_aux import asin_aux

# Degrees for each type.
FLOAT32_NUM = 2
FLOAT32_DEN = 2

FLOAT64_NUM = 8
FLOAT64_DEN = 6

EXTENDED_NUM = 8
EXTENDED_DEN = 8

DD_NUM = 14
DD_DEN = 14

FLOAT128_NUM = 16
FLOAT128_DEN = 14

# The interval for the approximation.
START = -(0.125 ** 0.5)
END = 0.125 ** 0.5

print("32-bit float\n\n")
RAT = tmpld.remez.rat_remez(asin_aux, FLOAT32_NUM, FLOAT32_DEN, START, END)
NUM = RAT[0]
DEN = RAT[1]
NUM_EVEN = [NUM[2 * k] for k in range(1 + (len(NUM) >> 1))]
DEN_EVEN = [DEN[2 * k] for k in range(1 + (len(DEN) >> 1))]
tmpld.remez.print_rat_coeffs(NUM_EVEN, DEN_EVEN, ctype = "float")

print("\n\n64-bit double\n\n")
RAT = tmpld.remez.rat_remez(asin_aux, FLOAT64_NUM, FLOAT64_DEN, START, END)
NUM = RAT[0]
DEN = RAT[1]
NUM_EVEN = [NUM[2 * k] for k in range(1 + (len(NUM) >> 1))]
DEN_EVEN = [DEN[2 * k] for k in range(1 + (len(DEN) >> 1))]
tmpld.remez.print_rat_coeffs(NUM_EVEN, DEN_EVEN)

print("\n\n80-bit extended\n\n")
RAT = tmpld.remez.rat_remez(asin_aux, EXTENDED_NUM, EXTENDED_DEN, START, END)
NUM = RAT[0]
DEN = RAT[1]
NUM_EVEN = [NUM[2 * k] for k in range(1 + (len(NUM) >> 1))]
DEN_EVEN = [DEN[2 * k] for k in range(1 + (len(DEN) >> 1))]
tmpld.remez.print_rat_coeffs(NUM_EVEN, DEN_EVEN, ctype = "ldouble")

print("\n\n128-bit double-double\n\n")
RAT = tmpld.remez.rat_remez(asin_aux, DD_NUM, DD_DEN, START, END)
NUM = RAT[0]
DEN = RAT[1]
NUM_EVEN = [NUM[2 * k] for k in range(1 + (len(NUM) >> 1))]
DEN_EVEN = [DEN[2 * k] for k in range(1 + (len(DEN) >> 1))]
tmpld.remez.print_rat_coeffs(NUM_EVEN, DEN_EVEN, ctype = "ldouble")

print("\n\n128-bit double-double\n\n")
RAT = tmpld.remez.rat_remez(asin_aux, FLOAT128_NUM, FLOAT128_DEN, START, END)
NUM = RAT[0]
DEN = RAT[1]
NUM_EVEN = [NUM[2 * k] for k in range(1 + (len(NUM) >> 1))]
DEN_EVEN = [DEN[2 * k] for k in range(1 + (len(DEN) >> 1))]
tmpld.remez.print_rat_coeffs(NUM_EVEN, DEN_EVEN, ctype = "ldouble")
