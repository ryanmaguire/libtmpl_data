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
#       Computes the Remez minimax coefficients for (asin(x) - x) / x^3.       #
################################################################################
#   Author: Ryan Maguire                                                       #
#   Date:   December 21, 2026.                                                 #
################################################################################
"""

# mpmath imported here.
import tmpld

# Algorithm for computing Remez coefficients given here.
import tmpld.remez

# Auxiliary arcsin function found here.
from asin_aux import asin_aux

# Degrees for each type.
FLOAT32_DEG = 2
FLOAT64_DEG = 10
EXTENDED_DEG = 12
DOUBLEDOUBLE_DEG = 22
FLOAT128_DEG = 24

# The interval for the polynomial.
START = -0.125
END = 0.125

print("32-bit float\n\n")
POLY = tmpld.remez.remez(asin_aux, FLOAT32_DEG, START, END)
POLY_EVEN = [POLY[2 * k] for k in range(1 + ((len(POLY) - 1) >> 1))]
POLY_EVEN.append(-1)
tmpld.remez.print_coeffs(POLY_EVEN, ctype = "float")

print("\n\n64-bit double\n\n")
POLY = tmpld.remez.remez(asin_aux, FLOAT64_DEG, START, END)
POLY_EVEN = [POLY[2 * k] for k in range(1 + ((len(POLY) - 1) >> 1))]
POLY_EVEN.append(-1)
tmpld.remez.print_coeffs(POLY_EVEN)

print("\n\n80-bit extended\n\n")
POLY = tmpld.remez.remez(asin_aux, EXTENDED_DEG, START, END)
POLY_EVEN = [POLY[2 * k] for k in range(1 + ((len(POLY) - 1) >> 1))]
POLY_EVEN.append(-1)
tmpld.remez.print_coeffs(POLY_EVEN, ctype = "ldouble")

print("\n\n128-bit double-double\n\n")
POLY = tmpld.remez.remez(asin_aux, DOUBLEDOUBLE_DEG, START, END)
POLY_EVEN = [POLY[2 * k] for k in range(1 + ((len(POLY) - 1) >> 1))]
POLY_EVEN.append(-1)
tmpld.remez.print_coeffs(POLY_EVEN, ctype = "ldouble")

print("\n\n128-bit double-double\n\n")
POLY = tmpld.remez.remez(asin_aux, FLOAT128_DEG, START, END)
POLY_EVEN = [POLY[2 * k] for k in range(1 + ((len(POLY) - 1) >> 1))]
POLY_EVEN.append(-1)
tmpld.remez.print_coeffs(POLY_EVEN, ctype = "ldouble")
