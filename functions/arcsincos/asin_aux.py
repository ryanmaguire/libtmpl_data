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
#       Provides the function (asin(x) - x) / x^3.                             #
################################################################################
#   Author: Ryan Maguire                                                       #
#   Date:   December 21, 2026.                                                 #
################################################################################
"""

# mpmath imported here.
import tmpld

# Helper function for computing asin and acos.
def asin_aux(val):
    """
        Function:
            asin_aux
        Purpose:
            Computes (asin(x) - x) / x^3 using mpmath.
    """
    if val == 0:
        return 1.0 / tmpld.mpmath.mpf(6.0)

    x_mpf = tmpld.mpmath.mpf(val)
    return (tmpld.mpmath.asin(x_mpf) - x_mpf) / x_mpf ** 3
