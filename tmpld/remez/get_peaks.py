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

# Arrays.
import numpy

# Computes the alternating peaks of yarr and returns the xarr values.
def get_peaks(xarr, yarr, n_pts, error):
    """
        Function:
            get_peaks
        Purpose:
            Given x-data xarr and y-data yarr, with len(xarr) = len(yarr),
            compute n_pts points xarr[n] where yarr alternates in sign,
            one per run of constant sign, including the point where |yarr| is
            largest. These are roughly the alternating peaks in the error.
        Arguments:
            xarr (numpy.array):
                The points in the x-axis the data corresponds to.
            yarr (numpy.array):
                The signed error f(x) - P(x) at the points in xarr.
            n_pts (int):
                The number of points to return.
            error (float / mpmath.mpf):
                The error term from the previous iteration of the
                Remez exchange algorithm.
        Output:
            peaks (numpy.array):
                The x-values corresponding to the alternating peaks of yarr.
    """

    # Peaks that are smaller than those from the previous iteration are not
    # needed and can be discarded. Create a small buffer below the previous
    # error. This will be used to search for new peaks.
    level = (1.0 - 1 / 2.0 ** 10) * abs(float(error))

    # Split the indices into intervals where yarr has constant sign.
    sign = numpy.sign(yarr)
    edges = numpy.flatnonzero(numpy.diff(sign)) + 1
    intervals = numpy.split(numpy.arange(len(yarr)), edges)
    maxind = []

    # Keep the largest |yarr| of each subinterval. If a skipped region leaves
    # two intervals of the same sign next to each other, keep the larger of the
    # two. This will correspond to a single peak for the two regions.
    for subinterval in intervals:
        ind = subinterval[numpy.argmax(numpy.abs(yarr[subinterval]))]

        # Skip indices that correspond to zero error (sign = 0) and peaks
        # peaks that are smaller than the threshold.
        if sign[ind] == 0 or abs(yarr[ind]) < level:
            continue

        # If maxind is non-empty, and if the current peak has the same sign as
        # the previous peak, we may need to swap peaks.
        if maxind and sign[ind] == sign[maxind[-1]]:

            # The previous peak has the same sign as the current peak.
            # Choose the larger of the two peaks and store this in maxind.
            if abs(yarr[ind]) > abs(yarr[maxind[-1]]):
                maxind[-1] = ind

        # Either maxind is empty, meaning we found our first peak, or
        # the previous peak has a different sign meaning we can add this new
        # peak to our list.
        else:
            maxind.append(ind)

    # Too few peaks is possible. In this case, choose any n_pts samples.
    if len(maxind) < n_pts:
        edges = [ind for ind in (0, len(yarr) - 1) if ind not in maxind]
        maxind = sorted(maxind + edges[0:n_pts - len(maxind)])

        # Abort if the exchange algorithm failed.
        if len(maxind) < n_pts:
            raise RuntimeError("get_peaks: too few alternating peaks.")

        return xarr[maxind]

    # Keep n_pts consecutive peaks that include the largest one. Of these
    # choices, take the one whose smallest peak is largest.
    top = int(numpy.argmax(numpy.abs(yarr[maxind])))
    first_index = max(top - n_pts + 1, 0)
    last_index = min(top, len(maxind) - n_pts)
    start = max(
        range(first_index, last_index + 1),
        key = lambda s: numpy.min(numpy.abs(yarr[maxind[s:s + n_pts]]))
    )

    # Return the points corresponding to peaks as an array.
    return xarr[maxind[start:start + n_pts]]
