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
#       Computes the rational Remez coefficients for asin near x = 5 / 8.      #
################################################################################
#   Author: Ryan Maguire                                                       #
#   Date:   December 21, 2026.                                                 #
################################################################################
"""

# Algorithm for computing Remez coefficients given here.
import tmpld.remez

# Auxiliary arcsin function found here.
from asin_shifted_aux import asin_shifted_aux

# 32-bit float.
print("32-bit float\n\n")
f64 = asin_shifted_aux(3.0 / 4.0, 5.0 / 8.0, 5.0 / 4.0)
(P, Q, _) = tmpld.remez.rat_remez(f64, 3, 2, 0.0, 0.25)
tmpld.remez.print_rat_coeffs(P, Q, ctype = "float")

# 64-bit double.
print("\n\n64-bit double\n\n")
f64 = asin_shifted_aux(3.0 / 4.0, 5.0 / 8.0, 5.0 / 4.0)
(P, Q, _) = tmpld.remez.rat_remez(f64, 7, 5, 0.0, 0.25)
tmpld.remez.print_rat_coeffs(P, Q)

# Right half [5/8, 3/4].
f_right = asin_shifted_aux(3.0 / 4.0, 11.0 / 16.0, 11.0 / 8.0)

# Left half [1/2, 5/8].
f_left = asin_shifted_aux(5.0 / 8.0, 9.0 / 16.0, 5.0 / 4.0)

# 80-bit extended precision.
print("\n\n80-bit extended\n\n")
(P, Q, _) = tmpld.remez.rat_remez(f_right, 7, 5, 0.0, 1.0 / 8.0)
tmpld.remez.print_rat_coeffs(P, Q, ctype = "ldouble")

(P, Q, _) = tmpld.remez.rat_remez(f_left, 6, 5, 0.0, 1.0 / 8.0)
tmpld.remez.print_rat_coeffs(P, Q, ctype = "ldouble")

# 128-bit double-double precision.
print("\n\n128-bit double-double\n\n")
(P, Q, _) = tmpld.remez.rat_remez(f_right, 11, 9, 0.0, 1.0 / 8.0)
tmpld.remez.print_rat_coeffs(P, Q, ctype = "ldouble")

(P, Q, _) = tmpld.remez.rat_remez(f_left, 10, 8, 0.0, 1.0 / 8.0)
tmpld.remez.print_rat_coeffs(P, Q, ctype = "ldouble")

# 128-bit double-double precision.
print("\n\n128-bit quadruple\n\n")
(P, Q, _) = tmpld.remez.rat_remez(f_right, 11, 10, 0.0, 1.0 / 8.0)
tmpld.remez.print_rat_coeffs(P, Q, ctype = "ldouble")

(P, Q, _) = tmpld.remez.rat_remez(f_left, 12, 8, 0.0, 1.0 / 8.0)
tmpld.remez.print_rat_coeffs(P, Q, ctype = "ldouble")
