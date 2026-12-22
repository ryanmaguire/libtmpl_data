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
#       Computes the rational minimax coefficients for sqrt.                   #
################################################################################
#   Author: Ryan Maguire                                                       #
#   Date:   May 19, 2025.                                                      #
################################################################################
"""

# Printer function found here.
from tmpld.remez import print_all_rat_remez_coeffs

# The auxiliary sqrt function is found here.
from sqrt_shift import sqrt_shift

# Degrees for each type.
NUMS = [1, 2, 3, 4, 4]
DENS = [1, 2, 3, 3, 4]

# The interval for the approximation.
START = 0.0
END = 1.0

# Print the coefficients for the minimax approximation.
print_all_rat_remez_coeffs(sqrt_shift, NUMS, DENS, START, END)
