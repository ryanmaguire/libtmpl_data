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
from tmpld.remez.rat_remez import rat_remez

# Printing function found here.
from tmpld.remez.print_rat_coeffs import print_rat_coeffs

# Function for printing all coefficients at all precisions.
def print_all_rat_remez_coeffs(func, nums, dens, start, end):
    """
        Prints the rational Remez coefficients for func at various precisions.
    """
    print("32-bit float\n\n")
    rat = rat_remez(func, nums[0], dens[0], start, end)
    num = rat[0]
    den = rat[1]
    num_even = [num[2 * k] for k in range(1 + (len(num) >> 1))]
    den_even = [den[2 * k] for k in range(1 + (len(den) >> 1))]
    print_rat_coeffs(num_even, den_even, ctype = "float")

    print("\n\n64-bit double\n\n")
    rat = rat_remez(func, nums[1], dens[1], start, end)
    num = rat[0]
    den = rat[1]
    num_even = [num[2 * k] for k in range(1 + (len(num) >> 1))]
    den_even = [den[2 * k] for k in range(1 + (len(den) >> 1))]
    print_rat_coeffs(num_even, den_even)

    print("\n\n80-bit extended\n\n")
    rat = rat_remez(func, nums[2], dens[2], start, end)
    num = rat[0]
    den = rat[1]
    num_even = [num[2 * k] for k in range(1 + (len(num) >> 1))]
    den_even = [den[2 * k] for k in range(1 + (len(den) >> 1))]
    print_rat_coeffs(num_even, den_even, ctype = "ldouble")

    print("\n\n128-bit double-double\n\n")
    rat = rat_remez(func, nums[3], dens[3], start, end)
    num = rat[0]
    den = rat[1]
    num_even = [num[2 * k] for k in range(1 + (len(num) >> 1))]
    den_even = [den[2 * k] for k in range(1 + (len(den) >> 1))]
    print_rat_coeffs(num_even, den_even, ctype = "ldouble")

    print("\n\n128-bit quadruple\n\n")
    rat = rat_remez(func, nums[4], dens[4], start, end)
    num = rat[0]
    den = rat[1]
    num_even = [num[2 * k] for k in range(1 + (len(num) >> 1))]
    den_even = [den[2 * k] for k in range(1 + (len(den) >> 1))]
    print_rat_coeffs(num_even, den_even, ctype = "ldouble")
