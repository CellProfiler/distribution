import multiprocessing
import os
import sys

if getattr(sys, "frozen", False) and "CP_JAVA_HOME" not in os.environ:
    _bundled_java_home = os.path.join(sys._MEIPASS, "Home")
    if os.path.isfile(os.path.join(_bundled_java_home, "lib", "server", "libjvm.dylib")):
        os.environ["CP_JAVA_HOME"] = _bundled_java_home

import cellprofiler.__main__

if __name__ == "__main__":
    # allows multiprocessing on Windows after freeze
    multiprocessing.freeze_support()
    cellprofiler.__main__.main()
