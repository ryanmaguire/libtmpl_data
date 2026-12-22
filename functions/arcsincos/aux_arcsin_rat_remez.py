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

# Printer function found here.
from tmpld.remez import print_all_rat_remez_coeffs

# Auxiliary arcsin function found here.
from asin_aux import asin_aux

# Degrees for each type.
NUMS = [4, 8, 10, 18, 20]
DENS = [2, 8, 10, 16, 18]

# The interval for the approximation.
START = -0.5
END = 0.5

print_all_rat_remez_coeffs(asin_aux, NUMS, DENS, START, END, even = True)
