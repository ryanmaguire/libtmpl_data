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
from tmpld.remez.print_all_remez_coeffs import print_all_remez_coeffs

# Auxiliary arcsin function found here.
from asin_aux import asin_aux

# Degrees for each type.
DEGS = [2, 10, 12, 22, 24]

# The interval for the polynomial.
START = -0.125
END = 0.125

# Print the coefficients.
print_all_remez_coeffs(asin_aux, DEGS, START, END, even = True)
