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
#       Routines for computing Remez polynomials.                              #
################################################################################
#   Author: Ryan Maguire                                                       #
#   Date:   January 8, 2023.                                                   #
################################################################################
"""

# Basic array manipulations.
import numpy

# Plots the difference function in the exchange algorithm.
import matplotlib.pyplot as plt

# mpmath is imported here.
import tmpld

# mpmath constants.
import tmpld.constants

# Rational evaluations via Horner's method.
from tmpld.rat.rat_eval import rat_eval

# Polynomial evaluation, used to check the denominator for roots.
from tmpld.poly.poly_eval import poly_eval

# Initial setup function.
from tmpld.remez.start_exchange import start_exchange

# Function for updating samples in the Remez exchange.
from tmpld.remez.reset_samples import reset_samples

# Function for performing the exchange step.
from tmpld.remez.perform_rational_remez_exchange import \
    perform_rational_remez_exchange

# Computes the rational Minimax function using the Remez exchange.
def rat_remez(func, num_deg, den_deg, start, end, interactive = False):
    """
        Function:
            rat_remez
        Purpose:
            Computes the Minimax rational approximation of a function f on a
            given interval of a specified degree using the Remez algorithm.
        Arguments:
            f (function):
                The function to be approximated.
            deg (int):
                The degree of the output Minimax polynomial.
            start (float):
                The left-most point of the interval f is approximated on.
            end (float):
                The right-most point of the interval f is approximated on.
        Keyword:
            interactive (Boolean):
                Boolean for plotting the intermediate results.
        Output:
            coeffs (list):
                The coefficients of the Minimax polynomial in ascending order
                in terms of the degrees.
    """

    # Convert the inputs to mpmath objects if necessary.
    xarr, farr, x_vals, y_vals = start_exchange(
        func, num_deg + den_deg, start, end
    )

    # Iteratively apply the Remez exchange algorithm until the error is decent.
    while True:

        # Compute the coefficient of the approximate Minimax polynomial.
        data = perform_rational_remez_exchange(x_vals, y_vals, num_deg, den_deg)

        # Compute the error. If the bumps are the same magnitude, stop.
        num = data[0:num_deg + 1]
        den = [tmpld.mpmath.mpf(1)] + data[num_deg + 1: num_deg + den_deg + 1]

        # A sign change in the denominator is a pole of P/Q in the interval.
        qarr = [poly_eval(den, x_val) for x_val in xarr]

        if min(qarr) <= 0 <= max(qarr):
            raise RuntimeError(
                "rat_remez: the denominator has a root in [start, end]."
            )

        yarr = numpy.array(
            [
                float(farr[k] - rat_eval(num, den, xarr[k]))
                for k in range(len(xarr))
            ]
        )

        # Plot the error. If the local extrema alternate and are of similar
        # magnitude, the algorithm is complete.
        if interactive:
            plt.plot(xarr, yarr)
            plt.show()

        # Check if we can stop.
        if input(f"Max Err = {numpy.abs(yarr).max()} | Stop? (y/n): ") == "y":
            return num, den, data[-1]

        # Reset the samples to the peaks and compute the function there.
        x_vals, y_vals = reset_samples(
            func, xarr, yarr, num_deg + den_deg + 2, data[-1]
        )
