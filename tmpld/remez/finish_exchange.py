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
#       Determines if the Remez exchange algorithm should terminate.           #
################################################################################
#   Author: Ryan Maguire                                                       #
#   Date:   December 17, 2026.                                                 #
################################################################################
"""

# Plots the difference function in the exchange algorithm.
import matplotlib.pyplot as plt

# Presents the current error to the user and checks if the algorithm should end.
def finish_exchange(xarr, yarr, interactive):
    """
        Function:
            finish_exchange
        Purpose:
            Optionally plots the current error, and then asks the user if the
            current error is tolerable for the exchange.
        Arguments:
            x_vals (list or array):
                The x-value data.
            y_vals (list or array):
                The values func(x_vals) where func is the function being
                approximated by the Minimax polynomial.
            interactive (Boolean):
                Boolean for plotting the intermediate results.
        Output:
            finished (Boolean):
                Boolean indicating if the exchange is complete.
    """

    # Optionally plot the error. If the local extrema alternate and are of
    # similar magnitude, the algorithm is complete.
    if interactive:
        plt.plot(xarr, yarr)
        plt.show()

    # Check if we can stop.
    if input(f"Max Err = {max(abs(yarr))} | Stop? (y/n): ") == "y":
        return True

    return False
