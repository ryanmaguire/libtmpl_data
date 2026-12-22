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
#   Date:   December 22, 2026.                                                 #
################################################################################
"""

# Algorithm for computing Remez coefficients given here.
from tmpld.remez.remez import remez

# Printing function found here.
from tmpld.remez.print_coeffs import print_coeffs

def print_coeffs_from_poly(poly, even, ctype):
    """
        Prints the coefficients for a rational approximation.
    """

    if even:
        error = poly[-1]
        poly = [poly[2 * k] for k in range(1 + (len(poly) >> 1))]
        poly.append(error)

    print_coeffs(poly, ctype = ctype)

# Function for printing all coefficients at all precisions.
def print_all_remez_coeffs(func, degs, start, end, even = False):
    """
        Prints the Remez coefficients for func at various precisions.
    """
    print("32-bit float\n\n")
    poly = remez(func, degs[0], start, end)
    ctype = "float"
    print_coeffs_from_poly(poly, even, ctype)

    print("\n\n64-bit double\n\n")
    poly = remez(func, degs[1], start, end)
    ctype = "double"
    print_coeffs_from_poly(poly, even, ctype)

    print("\n\n80-bit extended\n\n")
    poly = remez(func, degs[2], start, end)
    ctype = "ldouble"
    print_coeffs_from_poly(poly, even, ctype)

    print("\n\n128-bit double-double\n\n")
    poly = remez(func, degs[3], start, end)
    ctype = "ldouble"
    print_coeffs_from_poly(poly, even, ctype)

    print("\n\n128-bit quadruple\n\n")
    poly = remez(func, degs[4], start, end)
    ctype = "ldouble"
    print_coeffs_from_poly(poly, even, ctype)
