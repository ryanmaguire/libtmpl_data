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
#       Provides the function asin(x) expanded near 5 / 8.                     #
################################################################################
#   Author: Ryan Maguire                                                       #
#   Date:   December 21, 2026.                                                 #
################################################################################
"""

# mpmath imported here.
import tmpld

# Function maker for the shifted asin helper.
def asin_shifted_aux(val, center, offset):
    """
        Creates a function that computes asin centered about some value.
    """
    val_mpf = tmpld.mpmath.mpf(val)
    center_mpf = tmpld.mpmath.mpf(center)
    offset_mpf = tmpld.mpmath.mpf(offset)

    asin_center = tmpld.mpmath.asin(center_mpf)

    def func(x_val):
        denom = val_mpf - x_val - center_mpf

        if denom == 0:
            center_sq = center_mpf * center_mpf
            return 1 / tmpld.mpmath.sqrt(1 - center_sq) - offset_mpf

        numer = tmpld.mpmath.asin(val_mpf - x_val) - asin_center

        return numer / denom - offset_mpf

    return func
