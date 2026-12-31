utm
===

Bidirectional UTM-WGS84 converter for python

Usage
-----

.. code-block:: python

  >>> import utm

Latitude/Longitude to UTM
^^^^^^^^^^^^^^^^^^^^^^^^^

Convert a ``(latitude, longitude)`` tuple into an UTM coordinate:

.. code-block:: python

  >>> utm.from_latlon(51.2, 7.5)
  (395201.3103811303, 5673135.241182375, 32, 'U')

The syntax is ``utm.from_latlon(LATITUDE, LONGITUDE)``.

The return has the form ``(EASTING, NORTHING, ZONE_NUMBER, ZONE_LETTER)``.

You can also use NumPy arrays for ``LATITUDE`` and ``LONGITUDE``. In the
result ``EASTING`` and ``NORTHING`` will have the same shape.  ``ZONE_NUMBER``
and ``ZONE_LETTER`` are scalars and will be calculated for the first point of
the input. All other points will be set into the same UTM zone.  Therefore
it's a good idea to make sure all points are near each other.

.. code-block:: python

  >>> utm.from_latlon(np.array([51.2, 49.0]), np.array([7.5, 8.4]))
  (array([395201.31038113, 456114.59586214]),
   array([5673135.24118237, 5427629.20426126]),
   32,
   'U')


UTM to Latitude/Longitude
^^^^^^^^^^^^^^^^^^^^^^^^^

Convert an UTM coordinate into a ``(latitude, longitude)`` tuple:

.. code-block:: python

  >>> utm.to_latlon(340000, 5710000, 32, 'U')
  (51.51852098408468, 6.693872395145327)

The syntax is ``utm.to_latlon(EASTING, NORTHING, ZONE_NUMBER, ZONE_LETTER)``.

The return has the form ``(LATITUDE, LONGITUDE)``.

You can also use NumPy arrays for ``EASTING`` and ``NORTHING``. In the result
``LATITUDE`` and ``LONGITUDE`` will have the same shape.  ``ZONE_NUMBER`` and
``ZONE_LETTER`` are scalars.

.. code-block:: python

  >>> utm.to_latlon(np.array([395200, 456100]), np.array([5673100, 5427600]), 32, 'U')
  (array([51.19968297, 48.99973627]), array([7.49999141, 8.3998036 ]))


Since the zone letter is not strictly needed for the conversion you may also
the ``northern`` parameter instead, which is a named parameter and can be set
to either ``True`` or ``False``. Have a look at the unit tests to see how it
can be used.

The UTM coordinate system is explained on
`this <https://en.wikipedia.org/wiki/Universal_Transverse_Mercator_coordinate_system>`_
Wikipedia page.

UTM grid zone corners
^^^^^^^^^^^^^^^^^^^^^

Use a zone number and a latitude band letter to get four
``(latitude, longitude)`` pairs in degrees, clockwise from the northwest
corner. For example, zone 32V is wider than usual in southwestern Norway:

.. code-block:: python

  >>> utm.zone_to_latlon_corners(32, 'V')
  [(64, 3), (64, 12), (56, 12), (56, 3)]

The corners describe geographic boundaries. Adjacent zones share edges,
so a corner need not map back to the same zone. Zone 60 ends at +180 degrees.
The special widths in Norway and Svalbard are included. Nonexistent zones
32X, 34X and 36X raise ``utm.OutOfRangeError``.

Speed
-----

The library has been compared to the more generic pyproj library by running
the unit test suite through pyproj instead of utm. These are the results:

* with pyproj (without projection cache): 4.0 - 4.5 sec
* with pyproj (with projection cache): 0.9 - 1.0 sec
* with utm: 0.4 - 0.5 sec

NumPy arrays bring another speed improvement (on a different computer than the
previous test). Using ``utm.from_latlon(x, y)`` to convert one million points:

* one million calls (``x`` and ``y`` are floats): 1,000,000 × 90µs = 90s
* one call (``x`` and ``y`` are numpy arrays of one million points): 0.26s

Development
-----------

Setup development environment
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Using ``uv`` is the easiest:

* Run: ``uv sync``

Using ``pipx``:

* Run: ``pipx install -e . --pip-args="--group dev"``

Using ``pip`` requires manually setting up the virtual environment:

* Create and activate a new ``virtualenv``
* Run: ``python -m pip install -e . --group dev``

Run tests
^^^^^^^^^

After preparing the development environment, run the unit test suite by
calling ``pytest``.

Code style
^^^^^^^^^^

We use `ruff <https://docs.astral.sh/ruff/>`_ for linting and formatting,
using the default configuration, with minimal changes to ensure we're
meeting our desired python version support.

Changelog
---------

see `CHANGELOG.rst <CHANGELOG.rst>`_ file

Authors
-------

* Tobias Bieniek <Tobias.Bieniek@gmx.de>
* Torstein I. Bø

Maintainers
-----------

* Bart van Andel <bavanandel@gmail.com>

License
-------

MIT License

Copyright (c) 2012-2017 Tobias Bieniek <Tobias.Bieniek@gmx.de>

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
