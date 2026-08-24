# pinPythonScripts
These two scripts are some very old code (around the same time as the volume code) that I wrote to crack a provided 4 digit pin.

The `naiveHackPin.py` code is the first one I made. It use a very simple algorithm of just iterating over every possible pin until it's cracked.

The `enhhancedHackPin.py` code is the second one I made. It's a binary search algorithm that searches for the pin by taking the median of every number in the range of the pin (so from 0000 to 9999) and taking the median of the side that the PIN is on. Of course, it needs to know the PIN to work, but it was more a venture into a binary search algorithm than anything. You'll probably get a "maximum recursion depth exceeded" error though because it recursively calls a function to get the correct answer, and not having a limit on that would crash your computer. There is a way to get it working if you really want me to though.
