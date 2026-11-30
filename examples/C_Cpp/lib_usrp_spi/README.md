Building UHD application/library using CMake
=====================================

This directory contains a tiny example of a UHD-based application.
It is completely independent of the UHD source tree and can be compiled
from any path as long as UHD is currently installed on the current machine.

Requirements: **UHD 4.3.0 or later** (for `uhd::features::spi_getter_iface`) and a C++17 compiler.

* Ubuntu 24.04: `sudo apt install libuhd-dev uhd-host` (UHD 4.6.0) works.
* Ubuntu 22.04: the distribution package is UHD 4.1.0, which is too old
  (`Could not find a configuration file for package "UHD" that is compatible with requested version "4.3.0"`),
  please install UHD from the Ettus PPA instead:

      $ sudo add-apt-repository ppa:ettusresearch/uhd
      $ sudo apt-get update
      $ sudo apt-get install libuhd-dev uhd-host

To try it out, run these commands:

    $ mkdir build/
    $ cd build/
    $ cmake ..
    $ make install

`make install` writes **libusrp_fbs.so** to this directory, replacing the prebuilt one. Please always build it on your own machine:
the prebuilt libusrp_fbs.so was built on Ubuntu 18.04 against UHD 4.4.0 and Boost 1.65.1, so linking against it fails on newer systems
(`libuhd.so.4.4.0, needed by libusrp_fbs.so, not found`).

This will find the pre-installed libraries from [UHD libraries](https://github.com/EttusResearch/uhd) and [UHD Installation](https://files.ettus.com/manual/page_install.html#install_linux), then link and compile the example program. Include header directories and library names are automatically gathered.

See the CMakeLists.txt file to figure out how to set up a build system.
